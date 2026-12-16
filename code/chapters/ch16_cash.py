"""One bank statement, from the scan to the three numbers that say how long the firm can wait.

The invoice is a promise and the tokens are cash. This program runs the
OCR engine over the month's bank statement, reads the opening balance,
every line with its date and its direction, and the closing balance,
checks that the balance is the opening plus the lines, and computes the
three numbers of the recipe: the days from invoice to cleared payment,
the share of invoices paid on time, and the buffer in days --- the cash in
the account over the daily cost of being open, the owner's draw included.

    python3 code/chapters/ch16_cash.py
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/cash/statement.png")
OUT = pathlib.Path("examples/cash/statement.json")

INVOICED = datetime.date(2027, 3, 27)   # the day the acceptance line was signed
TERMS = 14          # days, from the invoice terms of Chapter 10
FILING = 50.00      # the confirmation statement, a year, GBP
DRAW = 1200.00      # what the owner takes out of the firm a month
MONTH_DAYS = 30.0
FLOOR_DAYS = 30.0   # the least buffer the firm will work on


def parse(text):
    """The opening balance, the lines and the closing balance."""
    d = {"lines": [], "missing": []}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"Opening:\s*([\d,]+\.\d\d)", line, re.I)
        if m:
            d["opening"] = float(m.group(1).replace(",", ""))
        m = re.match(r"Closing:\s*([\d,]+\.\d\d)", line, re.I)
        if m:
            d["closing"] = float(m.group(1).replace(",", ""))
        m = re.match(r"(\d{1,2} \w+)\s+(IN|OUT)\s+(.*?)\s+([\d,]+\.\d\d)$", line)
        if m:
            d["lines"].append({"day": m.group(1), "direction": m.group(2),
                               "what": m.group(3).strip(),
                               "amount": float(m.group(4).replace(",", ""))})
    for key, label in (("opening", "opening balance"), ("closing", "closing balance")):
        if key not in d:
            d["missing"].append(label)
    if not d["lines"]:
        d["missing"].append("any line")
    return d


def totals(d):
    """The money in and the money out of the month."""
    ins = sum(l["amount"] for l in d["lines"] if l["direction"] == "IN")
    outs = sum(l["amount"] for l in d["lines"] if l["direction"] == "OUT")
    return ins, outs


def check(d):
    """The balance is the opening plus the lines, and every line has a date."""
    problems = ["the statement has no %s" % m for m in d["missing"]]
    if "opening" in d and "closing" in d:
        ins, outs = totals(d)
        if abs(d["opening"] + ins - outs - d["closing"]) > 0.005:
            problems.append("the closing balance %.2f is not the opening %.2f plus %.2f in less %.2f out"
                            % (d["closing"], d["opening"], ins, outs))
    for l in d["lines"]:
        if not re.match(r"\d{1,2} \w+", l["day"]):
            problems.append("a line dated %s has no date" % l["day"])
    return problems


def money(d, invoiced, terms, filing, draw, month_days, floor_days):
    """Days to cash, the share paid on time and the buffer in days."""
    ins, outs = totals(d)
    paid = [l for l in d["lines"] if l["direction"] == "IN"]
    day = max(paid, key=lambda l: l["amount"])["day"] if paid else ""
    stamp = datetime.datetime.strptime(
        "%s %s" % (day, "2027" if day else "2027"), "%d %B %Y").date() if day else invoiced
    due = invoiced + datetime.timedelta(days=terms)
    monthly = outs + filing / 12.0
    daily = (monthly + draw) / month_days
    close = d.get("closing", 0.0)
    buffer = close / daily if daily else 0.0
    problems = []
    if stamp > due:
        problems.append("the invoice was paid %d days after the due date" % (stamp - due).days)
    if buffer < floor_days:
        problems.append("the buffer is %.1f days, under the %.0f the firm works on" % (buffer, floor_days))
    return {"days_to_cash": (stamp - invoiced).days, "on_time": 1 if stamp <= due else 0,
            "invoices": len(paid), "monthly": monthly, "daily": daily,
            "buffer": buffer, "paid": stamp, "due": due, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    ins, outs = totals(d)
    print("scan      %s → %d lines of the statement, tesseract" % (SCAN, len(d["lines"])))
    print("statement opening {:,.2f}, in {:,.2f}, out {:.2f}, closing {:,.2f}"
          .format(d.get("opening", 0.0), ins, outs, d.get("closing", 0.0)))
    problems = check(d)
    print("check     statement %s" % ("passed — the closing balance is the opening plus the lines in "
          "and out, and every line is dated" if not problems else "FAILED — " + "; ".join(problems)))
    m = money(d, INVOICED, TERMS, FILING, DRAW, MONTH_DAYS, FLOOR_DAYS)
    print("dates     invoiced 27 March 2027, paid %s: %d days to cash, on %d-day terms, %d of %d on time"
          % (m["paid"].strftime("%-d %B %Y"), m["days_to_cash"], TERMS, m["on_time"], m["invoices"]))
    print("money     costs a month {:.2f} plus a draw of {:,.2f}: {:.2f} a day over {:.1f}"
          .format(m["monthly"], DRAW, m["daily"], MONTH_DAYS))
    print("  the buffer        {:,.2f} over {:.2f} a day: {:.1f} days open"
          .format(d.get("closing", 0.0), m["daily"], m["buffer"]))
    print("  on time           %d of %d invoices, %d per cent"
          % (m["on_time"], m["invoices"], 100 * m["on_time"] // max(m["invoices"], 1)))
    print("check     money %s" % ("passed — the invoice cleared inside the terms and the buffer is "
          "longer than the firm's floor" if not m["problems"]
          else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "opening": d.get("opening"),
                               "closing": d.get("closing"), "lines": d["lines"],
                               "days_to_cash": m["days_to_cash"], "buffer_days": m["buffer"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

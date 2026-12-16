"""One year of obligations, from the scan to the cost of the paperwork.

A firm of one has no finance function to carry the dates, so the dates have
to be written where the ledger is. This program runs the OCR engine over the
year's obligation list, reads one block per obligation --- what triggers it,
the day it is due, the fee, the document that discharges it and the person
named against it --- checks the two rules the chapter states, that no line
is missing a date, a document or a name and that the return agrees with the
ledger, and prices the year: the fees, the half day, the share of income and
the days to the first date.

    python3 code/chapters/ch33_paperwork.py

It needs tesseract on the PATH and the standard library. It writes
examples/paperwork/obligations.json.
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/paperwork/obligations.png")
OUT = pathlib.Path("examples/paperwork/obligations.json")

TODAY = datetime.date(2027, 3, 1)   # the day the list is read
RATE = 45.00                        # the operator's hour, GBP
HALF_DAY = 4.0                      # hours the year's paperwork takes
CEILING = 0.05                      # the most of income the paperwork may cost


def parse(text):
    """The two income figures, the total fees and one block per obligation."""
    d = {"obligations": [], "missing": []}
    for label, key in (("INCOME IN THE LEDGER", "ledger"),
                       ("INCOME ON THE RETURN", "return"),
                       ("TOTAL FEES", "fees")):
        m = re.search(r"%s:\s*([\d,]+\.\d{2})" % label, text, re.I)
        if m:
            d[key] = float(m.group(1).replace(",", ""))
        else:
            d["missing"].append(label.lower())
    cur = None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"OBLIGATION:\s*(.+)$", line, re.I)
        if m:
            if cur:
                d["obligations"].append(cur)
            cur = {"obligation": m.group(1).strip(), "fee": 0.0}
            continue
        if cur is None:
            continue
        m = re.match(r"TRIGGER:\s*(.+)$", line, re.I)
        if m:
            cur["trigger"] = m.group(1).strip()
        m = re.match(r"DUE:\s*(.+)$", line, re.I)
        if m:
            cur["due"] = datetime.datetime.strptime(
                m.group(1).strip(), "%d %B %Y").date()
        m = re.match(r"FEE:\s*([\d,]+(?:\.\d{2})?)", line, re.I)
        if m:
            cur["fee"] = float(m.group(1).replace(",", ""))
        m = re.match(r"DOCUMENT:\s*(.+)$", line, re.I)
        if m:
            cur["document"] = m.group(1).strip()
        m = re.match(r"NAMED:\s*(.+)$", line, re.I)
        if m:
            cur["named"] = m.group(1).strip()
    if cur:
        d["obligations"].append(cur)
    if not d["obligations"]:
        d["missing"].append("any obligation")
    return d


def check(d):
    """No line without a date, a document and a name; the fees add to the
    total; and the return agrees with the ledger at the figure both state."""
    problems = []
    for o in d["obligations"]:
        for k in ("due", "document", "named"):
            if not o.get(k):
                problems.append("%s has no %s" % (o["obligation"], k))
    s = round(sum(o["fee"] for o in d["obligations"]), 2)
    if abs(s - d["fees"]) > 0.005:
        problems.append("the fees add to %.2f, not the %.2f stated" % (s, d["fees"]))
    if abs(d["ledger"] - d["return"]) > 0.005:
        problems.append("the return states %.2f, the ledger %.2f"
                        % (d["return"], d["ledger"]))
    return problems


def money(d):
    """The year: the fees, the half day, the share of income and the first
    date it is all due on."""
    fees = sum(o["fee"] for o in d["obligations"])
    hours = HALF_DAY * RATE
    total = fees + hours
    dated = sorted(d["obligations"], key=lambda o: o["due"])
    first = dated[0] if dated else None
    return {
        "fees": fees, "hours": hours, "total": total,
        "month": total / 12.0,
        "share": total / d["ledger"] if d["ledger"] else 0.0,
        "first": first,
        "days": (first["due"] - TODAY).days if first else 0,
        "overdue": [o["obligation"] for o in d["obligations"]
                    if o["due"] < TODAY],
    }


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the list, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("page     {} obligations, fees {:,.2f}, income {:,.2f} in the ledger "
          "and {:,.2f} on the return".format(len(d["obligations"]), d["fees"],
                                             d["ledger"], d["return"]))
    problems = check(d)
    print("check    page %s" % (
        "passed — every obligation has a date, a document and a name, the "
        "fees add to the total, and the return agrees with the ledger"
        if not problems else "FAILED — " + "; ".join(problems)))

    m = money(d)
    print("money    fees {:,.2f} plus half a day ({:.1f} hours at {:,.2f}): "
          "{:,.2f} a year".format(m["fees"], HALF_DAY, RATE, m["total"]))
    print("  the month         {:,.2f}".format(m["month"]))
    print("  the income        {:,.2f} of {:,.2f}: {:.1f} per cent"
          .format(m["total"], d["ledger"], 100 * m["share"]))
    if m["first"]:
        print("  the first date    {}, due {}: {} days".format(
            m["first"]["obligation"],
            m["first"]["due"].strftime("%-d %B %Y"), m["days"]))
    money_problems = []
    if m["share"] > CEILING:
        money_problems.append("the paperwork is %.1f per cent of income"
                              % (100 * m["share"]))
    if m["overdue"]:
        money_problems.append("past the date already: %s"
                              % ", ".join(m["overdue"]))
    print("check    money %s" % (
        "passed — the year's paperwork costs {:,.2f}, {:.1f} per cent of "
        "income, and the first date is {} days away".format(
            m["total"], 100 * m["share"], m["days"])
        if not money_problems else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN),
        "obligations": [dict(o, due=str(o.get("due")))
                        for o in d["obligations"]],
        "fees": m["fees"], "hours_cost": m["hours"], "total": m["total"],
        "month": m["month"], "share_income": m["share"],
        "days_to_first": m["days"],
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()

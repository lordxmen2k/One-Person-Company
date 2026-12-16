"""One acceptance line, from the scan to the signature that moves the risk and the invoice it dates.

The risk moves only as far as the client's written acceptance takes it. This
program runs the OCR engine over the acceptance line, reads the
deliverables, the parts of the package and its version, the person who
signed, the date and the invoice, holds the signature to the scope's own
list and the invoice to the signature's date, and works the money: the
fee the signature gates and the days from the brief to the signature and
to the cash.

    python3 code/chapters/ch15_handover.py
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/handover/acceptance.png")
OUT = pathlib.Path("examples/handover/acceptance.json")

SCOPE = 2           # deliverables in the scope of Chapter 9
PARTS = 5           # parts in the package
START = datetime.date(2027, 3, 2)   # the day the brief arrived


def parse(text):
    """The deliverables, the package, the signature, the dates and the invoice."""
    d = {"deliverables": [], "missing": []}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"Deliverable\s+(\d+):\s*(.*)$", line, re.I)
        if m:
            d["deliverables"].append(m.group(2).strip())
        m = re.match(r"Parts:\s*(\d+)", line, re.I)
        if m:
            d["parts"] = int(m.group(1))
        m = re.match(r"Version:\s*(\d+)", line, re.I)
        if m:
            d["version"] = int(m.group(1))
        m = re.match(r"Accepted by:\s*(.*)$", line, re.I)
        if m:
            d["accepted_by"] = m.group(1).strip()
        for label, key in (("Dated", "dated"), ("Invoiced", "invoiced")):
            m = re.match(label + r":\s*(.*)$", line, re.I)
            if m:
                d[key] = m.group(1).strip()
        m = re.match(r"Invoice:\s*(.*)$", line, re.I)
        if m:
            d["invoice"] = m.group(1).strip()
    for key, label in (("parts", "part count"), ("version", "version"),
                       ("accepted_by", "a signature"), ("dated", "a date")):
        if not d.get(key):
            d["missing"].append(label)
    if not d["deliverables"]:
        d["missing"].append("any deliverable")
    return d


def day(text):
    """A date written as 27 March 2027, or None."""
    m = re.search(r"(\d{1,2} \w+ \d{4})", text or "")
    return datetime.datetime.strptime(m.group(1), "%d %B %Y").date() if m else None


def check(d):
    """Every deliverable signed for, the package whole, the invoice not dated before the signature."""
    problems = ["the acceptance line has no %s" % m for m in d["missing"]]
    if d["deliverables"] and len(d["deliverables"]) != SCOPE:
        problems.append("%d deliverables signed for, and the scope names %d"
                        % (len(d["deliverables"]), SCOPE))
    if d.get("parts") and d["parts"] != PARTS:
        problems.append("the package has %d parts, and it takes %d" % (d["parts"], PARTS))
    dated, invoiced = day(d.get("dated")), day(d.get("invoiced") or d.get("dated"))
    if dated and invoiced and invoiced < dated:
        problems.append("the invoice is dated %s, before the acceptance on %s"
                        % (invoiced.strftime("%-d %B %Y"), dated.strftime("%-d %B %Y")))
    return problems


def money(text, dated, invoiced, terms, start):
    """The fee, the day it is due, and the days from the brief to the cash."""
    amount = re.search(r"([\d,]+(?:\.\d+)?)", text or "")
    fee = float(amount.group(1).replace(",", "")) if amount else 0.0
    due = invoiced + datetime.timedelta(days=terms)
    problems = []
    if not fee:
        problems.append("the invoice carries no amount")
    if invoiced < dated:
        problems.append("the invoice predates the signature")
    return {"fee": fee, "terms": terms, "due": due,
            "to_signature": (dated - start).days, "to_cash": (due - start).days,
            "problems": problems}


def main():
    d = parse(ocr(SCAN))
    dated, invoiced = day(d.get("dated")), day(d.get("invoiced") or d.get("dated"))
    terms = re.search(r"(\d+) days", d.get("invoice", ""))
    terms = int(terms.group(1)) if terms else 14
    print("scan      %s → the acceptance line, tesseract" % SCAN)
    print("package   %d deliverables, %d parts, version %s; accepted by %s on %s"
          % (len(d["deliverables"]), d.get("parts", 0), d.get("version", 0),
             d.get("accepted_by", ""), dated.strftime("%-d %B %Y") if dated else "no date"))
    problems = check(d)
    print("check     handover %s" % ("passed — every deliverable in the scope is signed for, the "
          "package has its five parts, and the invoice is not dated before the acceptance"
          if not problems else "FAILED — " + "; ".join(problems)))
    m = money(d.get("invoice", ""), dated, invoiced, terms, START)
    print("money     {:,.2f} invoiced on {}, due {}: {} days after the signature"
          .format(m["fee"], invoiced.strftime("%-d %B %Y"), m["due"].strftime("%-d %B %Y"),
                  m["terms"]))
    print("  from the brief    %d days to the signature, %d days to the cash"
          % (m["to_signature"], m["to_cash"]))
    print("  at risk            {:,.2f} until the line is signed; the invoice is not dated before it"
          .format(m["fee"]))
    print("check     money %s" % ("passed — the fee is invoiced on the signature and due on the "
          "terms" if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "deliverables": d["deliverables"],
                               "parts": d.get("parts"), "version": d.get("version"),
                               "accepted_by": d.get("accepted_by"), "dated": str(dated),
                               "invoiced": str(invoiced), "fee": m["fee"], "due": str(m["due"]),
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

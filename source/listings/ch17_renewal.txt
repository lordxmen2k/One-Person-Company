"""One renewal review, from the scan to the four tests and the cost of keeping the client.

The client will learn how the work was done and the renewal is decided
then. This program runs the OCR engine over the renewal review, reads the
two dates and the four tests --- repeat work, referral, price accepted,
complaints per deliverable --- holds the review to the rules of the
recipe, and prices the comparison the chapter turns on: the hour a review
takes against the hours it costs to find the same client again.

    python3 code/chapters/ch17_renewal.py
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/renewal/review.png")
OUT = pathlib.Path("examples/renewal/review.json")

CONTACTS = 8        # contacts to win one client, from Chapter 8
MINUTES = 30        # minutes a contact
CALL = 60.0         # minutes for the review call
HOUR = 50.00        # the operator's hour, GBP


def parse(text):
    """The dates, the four tests, the complaints, the deliverables and the fee."""
    d = {"missing": []}
    for line in text.splitlines():
        line = line.strip()
        for label, key in (("First delivered", "first"), ("Review date", "review"),
                           ("Repeat", "repeat"), ("Referral", "referral"),
                           ("Price", "price"), ("Complaints", "complaints"),
                           ("Deliverables", "deliverables"), ("Fee", "fee")):
            m = re.match(label + r":\s*(.*)$", line, re.I)
            if m:
                d[key] = m.group(1).strip()
    for key, label in (("first", "first delivery"), ("review", "review date"),
                       ("repeat", "repeat test"), ("referral", "referral test"),
                       ("price", "price test"), ("complaints", "complaints"),
                       ("deliverables", "deliverables"), ("fee", "fee")):
        if not d.get(key):
            d["missing"].append(label)
    return d


def day(text):
    """A date written as 27 March 2027, or None."""
    m = re.search(r"(\d{1,2} \w+ \d{4})", text or "")
    return datetime.datetime.strptime(m.group(1), "%d %B %Y").date() if m else None


def check(d):
    """Four tests answered, the review a year on, and no complaint unexplained."""
    problems = ["the review has no %s" % m for m in d["missing"]]
    first, review = day(d.get("first")), day(d.get("review"))
    if first and review and not 330 <= (review - first).days <= 400:
        problems.append("the review is %d days after the delivery, not a year on" % (review - first).days)
    complaints = re.search(r"(\d+)", d.get("complaints", ""))
    deliverables = re.search(r"(\d+)", d.get("deliverables", ""))
    if complaints and deliverables and int(complaints.group(1)) > int(deliverables.group(1)):
        problems.append("more complaints than deliverables: the check is failing")
    for key in ("repeat", "referral"):
        if d.get(key, "").strip().lower() not in ("yes", "no"):
            problems.append("the %s test is not answered yes or no" % key)
    return problems


def money(contacts, minutes, call, hour, complaints, deliverables):
    """The hour a review takes against the hours it costs to find the client again."""
    finding = contacts * minutes / 60.0
    keep = call / 60.0
    problems = []
    if finding <= keep:
        problems.append("finding a client is not dearer than keeping one")
    if not call:
        problems.append("a review that takes no time was not taken")
    return {"finding_hours": finding, "keep_hours": keep,
            "finding_cost": finding * hour, "keep_cost": keep * hour,
            "ratio": finding / keep if keep else 0.0,
            "complaints_a_deliverable": complaints / deliverables if deliverables else 0.0,
            "problems": problems}


def main():
    d = parse(ocr(SCAN))
    first, review = day(d.get("first")), day(d.get("review"))
    c = re.search(r"(\d+)", d.get("complaints", ""))
    n = re.search(r"(\d+)", d.get("deliverables", ""))
    complaints = int(c.group(1)) if c else 0
    deliverables = int(n.group(1)) if n else 0
    print("scan      %s → a renewal review, tesseract" % SCAN)
    print("client    first delivered %s, reviewed %s; %d deliverables, %s"
          % (first.strftime("%-d %B %Y") if first else "no date",
             review.strftime("%-d %B %Y") if review else "no date", deliverables, d.get("fee", "")))
    print("tests     repeat %s, referral %s, price %s, complaints %d of %d deliverables"
          % (d.get("repeat", ""), d.get("referral", ""), d.get("price", ""), complaints, deliverables))
    problems = check(d)
    print("check     review %s" % ("passed — four tests answered, the review is a year on and no "
          "complaint is unexplained" if not problems else "FAILED — " + "; ".join(problems)))
    m = money(CONTACTS, MINUTES, CALL, HOUR, complaints, deliverables)
    print("money     keeping the client is an hour's call: %.2f at %.2f an hour"
          % (m["keep_cost"], HOUR))
    print("  replacing it      %d contacts at %d minutes: %.1f hours, %.2f"
          % (CONTACTS, MINUTES, m["finding_hours"], m["finding_cost"]))
    print("  the ratio         %.1f hours to find a client against %.1f to keep one"
          % (m["finding_hours"], m["keep_hours"]))
    print("check     money %s" % ("passed — the review hour is shorter than the finding it replaces"
          if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "first": d.get("first"), "review": d.get("review"),
                               "repeat": d.get("repeat"), "referral": d.get("referral"),
                               "price": d.get("price"), "complaints": complaints,
                               "deliverables": deliverables, "fee": d.get("fee"),
                               "keep_cost": m["keep_cost"], "finding_cost": m["finding_cost"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

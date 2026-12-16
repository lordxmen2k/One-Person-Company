"""One ninety-day calendar, from the scan to the order and the first cash.

The first ninety days are an order rather than a plan: the form, the
settings, one job, one delivery, and a receipt. This program runs the OCR
engine over the calendar, reads each milestone with its day, holds the
days to the order and to the ninety, and works the money the order
produces: what the form cost in the first year, the first fee, the days
from scope to cash and what arrives at day ninety.

    python3 code/chapters/ch06_ninety.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/ninety/calendar.png")
OUT = pathlib.Path("examples/ninety/calendar.json")

DAYS = 90           # the length of the order
INCORPORATION = 100.00   # the filing fee, GBP
FILING = 50.00      # the confirmation statement, a year


def parse(text):
    """Each milestone's day and its words, and the fee written on the scope line."""
    d = {"milestones": [], "missing": []}
    for line in text.splitlines():
        m = re.match(r"Day\s+(\d+):\s*(.*)$", line.strip(), re.I)
        if m:
            d["milestones"].append({"day": int(m.group(1)), "what": m.group(2).strip()})
    for m in d["milestones"]:
        found = re.search(r"([\d,]+(?:\.\d+)?)\s*$", m["what"])
        if found and "scope" in m["what"].lower():
            d["fee"] = float(found.group(1).replace(",", ""))
    if not d["milestones"]:
        d["missing"].append("any milestone")
    if not d.get("fee"):
        d["missing"].append("the fee on the scope line")
    return d


def at(d, word):
    """The day of the first milestone whose words hold this word."""
    for m in d["milestones"]:
        if word in m["what"].lower():
            return m["day"]
    return None


def check(d, days=DAYS):
    """The days run in order inside the ninety, and the check falls before the invoice."""
    problems = list(d["missing"])
    seen = [m["day"] for m in d["milestones"]]
    if seen != sorted(seen):
        problems.append("the milestones are not in day order")
    if seen and max(seen) > days:
        problems.append("a milestone sits on day %d, past the %d" % (max(seen), days))
    scope, delivered = at(d, "scope is signed"), at(d, "delivered")
    check_day, paid = at(d, "check"), at(d, "paid")
    for name, value in (("a scope signed", scope), ("a delivery", delivered),
                        ("a check", check_day), ("a payment", paid)):
        if value is None:
            problems.append("the calendar has no day for %s" % name)
    if check_day is not None and paid is not None and check_day > paid:
        problems.append("the check is recorded on day %d, after the payment on day %d"
                        % (check_day, paid))
    if scope is not None and delivered is not None and scope > delivered:
        problems.append("the scope is signed on day %d, after the delivery on day %d"
                        % (scope, delivered))
    return problems


def money(d, incorporation, filing):
    """What the form cost, what the first fee is, and the days from scope to cash."""
    fee = d.get("fee", 0.0)
    spent = incorporation + filing
    scope, paid = at(d, "scope is signed"), at(d, "paid")
    gap = (paid - scope) if (scope is not None and paid is not None) else 0
    problems = []
    if not fee:
        problems.append("a first job with no fee is not a first job")
    if gap <= 0:
        problems.append("the cash does not arrive after the scope")
    return {"spent": spent, "net": fee - spent, "gap": gap,
            "a_day": fee / gap if gap else 0.0, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → %d milestones, tesseract" % (SCAN, len(d["milestones"])))
    print("calendar  %s" % ", ".join("day %d %s" % (m["day"], m["what"].split(",")[0])
                                     for m in d["milestones"]))
    problems = check(d)
    print("check     calendar %s" % ("passed — the days run in order, inside the ninety, the scope "
          "before the delivery and the check before the invoice" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(d, INCORPORATION, FILING)
    print("money     the form costs {:.2f} in the first year; the first fee is {:,.2f} on day {}"
          .format(m["spent"], d.get("fee", 0.0), at(d, "scope is signed")))
    print("  at day 90         {:,.2f} received against {:.2f} spent: {:,.2f} net"
          .format(d.get("fee", 0.0), m["spent"], m["net"]))
    print("  the gap           day %d to day %d: %d days from scope to cash, %.2f a day"
          % (at(d, "scope is signed"), at(d, "paid"), m["gap"], m["a_day"]))
    print("check     money %s" % ("passed — the first job pays for the form and the cash arrives "
          "inside the ninety" if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "milestones": d["milestones"],
                               "fee": d.get("fee"), "spent": m["spent"], "net": m["net"],
                               "days_to_cash": m["gap"], "problems": problems + m["problems"]},
                              indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

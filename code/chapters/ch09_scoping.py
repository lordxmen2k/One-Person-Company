"""One client brief, from the scan to the four-field scope and the day rate it carries.

The brief arrives as a scan and the scope is the hour after the call. This
program runs the OCR engine over the brief, reads the received and due
dates, the staff count, the budget and the questions asked, writes the
four fields of the scope from them --- the summary, the deliverables, the
risks and the estimate in days --- and prices the estimate: the day rate
the fee carries and what a day over it does.

    python3 code/chapters/ch09_scoping.py
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/scoping/brief.png")
OUT = pathlib.Path("examples/scoping/scope.json")

BUILD = 2.0        # days to build the deliverable
REVIEW = 1.0       # days to review it, a price of its own
REVISIONS = 1.0    # the revision allowance, days
HOURS = 6.0        # hours in a working day
FLOOR = 250.00     # the least day rate the operator works for, GBP
RISKS = ["the policy could be read as legal advice, so it says it is not",
         "the client may not accept agent-produced work"]


def field(text, label):
    """The value of a labelled line of the brief, or an empty string."""
    for line in text.splitlines():
        line = line.strip()
        if line.lower().startswith(label.lower() + ":"):
            return line.split(":", 1)[1].strip()
    return ""


def day(text):
    """A date written as 2 March 2027, or None."""
    m = re.search(r"(\d{1,2} \w+ \d{4})", text or "")
    if not m:
        return None
    return datetime.datetime.strptime(m.group(1), "%d %B %Y").date()


def number(text):
    """The first number in a line, or None."""
    m = re.search(r"([\d,]+(?:\.\d+)?)", text or "")
    return float(m.group(1).replace(",", "")) if m else None


def working_days(start, end):
    """The weekdays from the day after the brief to the day it is due."""
    n, d = 0, start
    while d < end:
        d += datetime.timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


def parse(text):
    """The five facts the scope is built from, and any it could not find."""
    b = {"received": day(field(text, "Received")), "due": day(field(text, "Due")),
         "staff": number(field(text, "Staff")), "drawing": number(field(text, "Drawing")),
         "budget": number(field(text, "Budget")), "asked": field(text, "Asked")}
    b["missing"] = [k for k in ("received", "due", "staff", "budget", "asked") if not b[k]]
    return b


def estimate():
    """The days the scope states: the build, the review and the allowance."""
    return BUILD + REVIEW + REVISIONS


def check(b):
    """Every fact present, the days inside the calendar, and the day rate over the floor."""
    problems = ["the brief has no %s" % k for k in b["missing"]]
    if b["received"] and b["due"] and estimate() > working_days(b["received"], b["due"]):
        problems.append("the estimate of %.1f days does not fit the %.0f working days"
                        % (estimate(), working_days(b["received"], b["due"])))
    if b["budget"] and b["budget"] / estimate() < FLOOR:
        problems.append("the budget is %.2f a day, under the %.2f floor"
                        % (b["budget"] / estimate(), FLOOR))
    return problems


def money(budget, days, hours, floor):
    """The day rate the fee carries, and the rate a day over would leave."""
    rate = budget / days if days else 0.0
    over = budget / (days + 1) if days else 0.0
    problems = []
    if days and rate < floor:
        problems.append("a day comes to %.2f, under the %.2f floor" % (rate, floor))
    return {"rate": rate, "over": over, "hour": rate / hours if hours else 0.0,
            "over_short": floor - over if over < floor else 0.0, "problems": problems}


def main():
    text = ocr(SCAN)
    b = parse(text)
    lines = [l for l in text.splitlines() if l.strip()]
    print("scan      %s → %d lines of the brief, tesseract" % (SCAN, len(lines)))
    print("brief     Larkspur & Co, {:.0f} staff, {:.0f} drawing, budget {:,.2f}"
          .format(b["staff"], b["drawing"], b["budget"]))
    print("          received %s, due %s: %d working days"
          % (b["received"].strftime("%-d %B %Y"), b["due"].strftime("%-d %B %Y"),
             working_days(b["received"], b["due"])))
    problems = check(b)
    print("scope     summary, 2 deliverables, %d risks, %.1f days (%.1f build, %.1f review, %.1f allowance)"
          % (len(RISKS), estimate(), BUILD, REVIEW, REVISIONS))
    print("check     scope %s" % ("passed — five facts, a due date the days fit, and a day rate over the floor"
          if not problems else "FAILED — " + "; ".join(problems)))
    m = money(b["budget"], estimate(), HOURS, FLOOR)
    print("money     {:,.2f} over {:.1f} days: {:.2f} a day, {:.2f} an hour at {:.1f} hours"
          .format(b["budget"], estimate(), m["rate"], m["hour"], HOURS))
    print("  a day over        {:,.2f} over {:.1f} days: {:.2f}, {:.2f} under the floor"
          .format(b["budget"], estimate() + 1, m["over"], m["over_short"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "received": str(b["received"]),
                               "due": str(b["due"]), "staff": b["staff"],
                               "budget": b["budget"],
                               "scope": {"summary": "A one-page AI use policy answering the %s "
                                         "questions the staff asked." % b["asked"].split()[0],
                                         "deliverables": ["one page AI use policy in the staff's words",
                                                          "one page record of the risks"],
                                         "risks": RISKS, "estimate_days": estimate()},
                               "day_rate": m["rate"], "problems": problems + m["problems"]},
                              indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

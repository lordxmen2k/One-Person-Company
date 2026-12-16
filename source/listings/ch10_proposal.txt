"""One fee proposal, from the scan to the day rate it carries and the discount it refuses.

The scope is signed and the proposal has to carry a number. This program
runs the OCR engine over the proposal, reads the build, the review, the
revisions, the fee and the terms, checks that the review is a priced line,
that the days agree with the scope's estimate and that the fee clears the
operator's day floor, and works out what the buyer is asking for when the
price is built from the two days the build took.

    python3 code/chapters/ch10_proposal.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/proposal/quote.png")
OUT = pathlib.Path("examples/proposal/quote.json")

ESTIMATE = 4.0      # the days the scope states
HOURS = 6.0         # hours in a working day
FLOOR = 250.00      # the least day rate the operator works for, GBP


def field(text, label):
    """The value of a labelled line of the proposal, or an empty string."""
    for line in text.splitlines():
        line = line.strip()
        if line.lower().startswith(label.lower() + ":"):
            return line.split(":", 1)[1].strip()
    return ""


def number(text):
    """The first number in a line, or None."""
    m = re.search(r"([\d,]+(?:\.\d+)?)", text or "")
    return float(m.group(1).replace(",", "")) if m else None


def parse(text):
    """The five figures of the proposal, and any it could not find."""
    d = {"build": number(field(text, "Build")), "review": number(field(text, "Review")),
         "revisions": number(field(text, "Revisions")), "fee": number(field(text, "Fee")),
         "terms": number(field(text, "Terms")),
         "work": field(text, "Work")}
    d["missing"] = [k for k in ("build", "review", "revisions", "fee", "terms") if not d[k]]
    return d


def check(d):
    """The review is a priced line, the days match the estimate, the fee clears the floor."""
    problems = ["the proposal has no %s" % k for k in d["missing"]]
    days = d["days"]
    if days != ESTIMATE:
        problems.append("the days come to %.1f, and the scope states %.1f" % (days, ESTIMATE))
    if not d["review"]:
        problems.append("the review is not a line of its own")
    if d["fee"] and days and d["fee"] / days < FLOOR:
        problems.append("the fee is %.2f a day, under the %.2f floor" % (d["fee"] / days, FLOOR))
    return problems


def money(build, review, revisions, fee, hours, floor):
    """The day rate, the review's share of the fee, and the price built from the build."""
    days = build + review + revisions
    rate = fee / days if days else 0.0
    problems = []
    if rate < floor:
        problems.append("a day comes to %.2f, under the %.2f floor" % (rate, floor))
    return {"days": days, "rate": rate, "hour": rate / hours if hours else 0.0,
            "over": fee / (days + 1) if days else 0.0,
            "review_share": review / days if days else 0.0,
            "from_build": build * rate,
            "from_build_rate": build * rate / days if days else 0.0,
            "problems": problems}


def main():
    d = parse(ocr(SCAN))
    d["days"] = (d["build"] or 0.0) + (d["review"] or 0.0) + (d["revisions"] or 0.0)
    print("scan      %s → the proposal, tesseract" % SCAN)
    print("quote     %s: build %.1f days, review %.1f day, revisions %.1f day, fee %.2f, terms %.0f days"
          % (d["work"], d["build"], d["review"], d["revisions"], d["fee"], d["terms"]))
    problems = check(d)
    print("check     proposal %s" % ("passed — the review is a priced line, the days match the "
          "scope, and the fee clears the floor" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(d["build"], d["review"], d["revisions"], d["fee"], HOURS, FLOOR)
    print("money     %.2f over %.1f days: %.2f a day, %.2f an hour at %.1f hours"
          % (d["fee"], m["days"], m["rate"], m["hour"], HOURS))
    print("  the review's share  {:,.2f} of {:,.2f}, {:.0f} per cent of the fee"
          .format(m["review_share"] * d["fee"], d["fee"], m["review_share"] * 100))
    print("  a day over          %.2f over %.1f days: %.2f, under the %.2f floor"
          % (d["fee"], m["days"] + 1, m["over"], FLOOR))
    print("  priced from the build  {:,.2f}: {:.2f} a day over the {:.1f} the job takes"
          .format(m["from_build"], m["from_build_rate"], m["days"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "quote": d, "day_rate": m["rate"],
                               "review_share": m["review_share"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

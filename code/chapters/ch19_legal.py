"""One lease, from the scan to the fee.

The document arrives as an image. This program runs the OCR engine over
it, reads the terms out of the text that comes back, checks the arithmetic
that runs through them, and then does the sum a firm of one quotes from:
the minutes a matter takes with an agent drafting, the review that does
not shrink, the fee, and the matters a month that implies.

    python3 code/chapters/ch19_legal.py

It needs tesseract on the PATH (5.3 was used for the scan in the
repository) and the standard library otherwise. It writes
examples/legal/matter.json.
"""

import calendar
import datetime
import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/legal/lease.png")
OUT = pathlib.Path("examples/legal/matter.json")

FEE = 750.00          # what the client agreed for the matter, GBP
MONTH_HOURS = 110     # billable hours the operator has to sell in a month
AGENT_COST = 0.03     # what the ledger says the drafts cost, in GBP
CONSENT = 15          # minutes given to the client before the first prompt

# task, minutes alone, minutes with an agent draft, minutes of review
TASKS = [
    ("chronology",     150, 60, 35),
    ("authority list",  90, 30, 45),
    ("first draft",    240, 75, 90),
]

WORD = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
        "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
        "twelve": 12}

FIELD = {
    "landlord": r"LANDLORD:\s*(.+)",
    "tenant": r"TENANT:\s*(.+)",
    "property": r"PROPERTY:\s*(.+)",
    "term": r"TERM:\s*(\d+)\s*months?\s+from\s+(\d{1,2} \w+ \d{4})",
    "rent": r"RENT:\s*GBP\s*([\d,]+\.\d{2})",
    "deposit": r"DEPOSIT:\s*GBP\s*([\d,]+\.\d{2}),\s*(\w+)\s+weeks",
    "notice": r"NOTICE:\s*(\w+)\s+months?.{0,40}?not before\s+(\d{1,2} \w+ \d{4})",
}


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def add_months(day, months):
    """The same day some months on, clamped to the end of a short month."""
    y, m = divmod(day.month - 1 + months, 12)
    y, m = day.year + y, m + 1
    return datetime.date(y, m, min(day.day, calendar.monthrange(y, m)[1]))


def day_of(text):
    return datetime.datetime.strptime(text, "%d %B %Y").date()


def parse(text):
    """The labelled terms of the lease, or None for any label not found."""
    found = {k: re.search(p, text, re.I) for k, p in FIELD.items()}
    missing = sorted(k for k, m in found.items() if m is None)
    if missing:
        return None, missing
    money = lambda s: float(s.replace(",", ""))
    start = day_of(found["term"].group(2))
    months = int(found["term"].group(1))
    notice = WORD.get(found["notice"].group(1).lower())
    weeks = WORD.get(found["deposit"].group(2).lower())
    return {
        "landlord": found["landlord"].group(1).strip(),
        "tenant": found["tenant"].group(1).strip(),
        "property": found["property"].group(1).strip(),
        "start": start,
        "end": add_months(start, months) - datetime.timedelta(days=1),
        "months": months,
        "rent": money(found["rent"].group(1)),
        "deposit": money(found["deposit"].group(1)),
        "weeks": weeks,
        "notice": notice,
        "not_before": day_of(found["notice"].group(2)),
    }, []


def check_lease(t):
    """The arithmetic a lease is read for: the deposit ties to the weeks the
    document states, and notice served on the first permitted day ends
    inside the term."""
    problems = []
    if t["weeks"] is None or t["notice"] is None:
        problems.append("a number in words was not read")
        return problems
    five = t["rent"] * 12 / 52 * t["weeks"]
    if abs(five - t["deposit"]) > 0.005:
        problems.append("the deposit does not tie to %d weeks at this rent: %.2f"
                        % (t["weeks"], five))
    if t["not_before"] < t["start"]:
        problems.append("notice may be served before the term starts")
    ends = add_months(t["not_before"], t["notice"])
    if ends > t["end"]:
        problems.append("notice on the first permitted day ends after the term")
    return problems


def minutes(tasks, consent):
    """Minutes for the matter alone, minutes drafted, and minutes of review."""
    alone = sum(t[1] for t in tasks) + consent
    draft = sum(t[2] for t in tasks) + consent
    review = sum(t[3] for t in tasks)
    return {"alone": alone, "draft": draft, "review": review,
            "total": draft + review}


def check_matter(tasks, consent):
    """The rule of the recipe: consent before the prompt, review on every
    drafted task, and a matter that is not longer than it was by hand."""
    problems = []
    if consent <= 0:
        problems.append("no time is given to consent before the first prompt")
    for name, alone, draft, review in tasks:
        if draft < alone and review <= 0:
            problems.append("%s is drafted by the agent and never reviewed" % name)
    m = minutes(tasks, consent)
    if m["total"] > m["alone"]:
        problems.append("the matter takes longer than it did by hand")
    return problems


def main():
    text = ocr(SCAN)
    t, missing = parse(text)
    print("scan     %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if t is None:
        print("check    FAILED — the scan did not yield: %s" % ", ".join(missing))
        raise SystemExit(1)
    lease = check_lease(t)
    print("terms    %s and %s — %s" % (t["landlord"], t["tenant"], t["property"]))
    print("         %d months, %s to %s"
          % (t["months"], t["start"].strftime("%-d %B %Y"), t["end"].strftime("%-d %B %Y")))
    print("         rent {:,.2f} a month; deposit {:,.2f} for {} weeks of rent"
          .format(t["rent"], t["deposit"], t["weeks"]))
    print("         notice %d months, not before %s; served then it ends %s"
          % (t["notice"], t["not_before"].strftime("%-d %B %Y"),
             add_months(t["not_before"], t["notice"]).strftime("%-d %B %Y")))
    print("check    lease %s" % ("passed — the deposit ties to the weeks stated "
          "and the notice ends inside the term" if not lease
          else "FAILED — " + "; ".join(lease)))

    m = minutes(TASKS, CONSENT)
    alone = MONTH_HOURS * 60.0 / m["alone"]
    with_it = MONTH_HOURS * 60.0 / m["total"]
    print("matter   fixed fee %.2f, %d hours a month, agent cost %.2f"
          % (FEE, MONTH_HOURS, AGENT_COST))
    print("  %-16s %5s %6s %6s" % ("task", "alone", "draft", "review"))
    for name, a, d, r in TASKS:
        print("  %-16s %5d %6d %6d" % (name, a, d, r))
    print("  %-16s %5d %6d %6d" % ("total", m["alone"], m["draft"], m["review"]))
    print("  %-16s %9.2f %6.2f" % ("fee per hour", FEE / (m["alone"] / 60.0),
                                    FEE / (m["total"] / 60.0)))
    print("  %-16s %9.1f %6.1f" % ("matters a month", alone, with_it))
    print("  {:<16s} {:>9,.2f} {:>6,.2f}".format(
        "margin a month", alone * (FEE - AGENT_COST), with_it * (FEE - AGENT_COST)))
    problems = check_matter(TASKS, CONSENT)
    print("check    matter %s" % ("passed — consent is taken, every drafted "
          "task is reviewed, and the matter is no longer than it was"
          if not problems else "FAILED — " + "; ".join(problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "matter": "lease dispute",
        "document": str(SCAN),
        "terms": {k: (str(v) if not isinstance(v, (int, float)) else v)
                  for k, v in t.items()},
        "minutes": m, "fee": FEE, "month_hours": MONTH_HOURS,
        "matters_a_month": {"alone": alone, "total": with_it},
        "problems": lease + problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if lease or problems else 0)


if __name__ == "__main__":
    main()

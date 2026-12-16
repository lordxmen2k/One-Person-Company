"""One review record, from the scan to the verdict, the error rate and the review share.

The reading can be delegated and the accepting cannot. This program runs
the OCR engine over the review record, reads the verdict, the named
checker, the external check, and the problems with the fix for each,
holds the record to the rules a negative verdict cannot break, and prices
the review: the minutes it takes by hand against the minutes it takes
with a maker's problem list, the error rate of the period and the share
of the week the review consumes.

    python3 code/chapters/ch13_verdict.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/verdict/verdict.png")
OUT = pathlib.Path("examples/verdict/verdict.json")

ALONE = 60.0        # minutes to review one deliverable by hand
READ = 15.0         # minutes to read the list of problems a reviewer returned
DECIDE = 20.0       # minutes to accept or send back, which is the operator's
REVIEWED = 12       # deliverables a person reviewed in the period
CHANGED = 3         # of those, the ones the person changed
WEEK_HOURS = 30.0   # hours in the working week


def parse(text):
    """The verdict, the checker, the external check and the problems with their fixes."""
    d = {"verdict": "", "checker": "", "external": "", "problems": [], "fixes": {}, "missing": []}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"Verdict:\s*(.*)$", line, re.I)
        if m:
            d["verdict"] = m.group(1).strip().lower()
        m = re.match(r"Checker:\s*(.*)$", line, re.I)
        if m:
            d["checker"] = m.group(1).strip()
        m = re.match(r"External check:\s*(.*)$", line, re.I)
        if m:
            d["external"] = m.group(1).strip()
        m = re.match(r"PROBLEM\s+(\d+):\s*(.*)$", line, re.I)
        if m:
            d["problems"].append([int(m.group(1)), m.group(2).strip(), ""])
        m = re.match(r"FIX\s+(\d+):\s*(.*)$", line, re.I)
        if m:
            d["fixes"][int(m.group(1))] = m.group(2).strip()
    for problem in d["problems"]:
        problem[2] = d["fixes"].get(problem[0], "")
    for key, label in (("verdict", "a verdict"), ("checker", "a named checker"),
                       ("external", "an external check")):
        if not d[key]:
            d["missing"].append(label)
    return d


def check(d):
    """A permitted verdict, a checker, an external check, and a fix for every problem."""
    problems = ["the record has no %s" % m for m in d["missing"]]
    if d["verdict"] and d["verdict"] not in ("accept", "revise", "reject"):
        problems.append("the verdict is %s, which is not one of the three" % d["verdict"])
    if d["verdict"] in ("revise", "reject") and not d["problems"]:
        problems.append("a %s verdict that names no problem" % d["verdict"])
    for p in d["problems"]:
        if not p[2]:
            problems.append("problem %d has no fix" % p[0])
    return problems


def money(alone, read, decide, reviewed, changed, week_hours):
    """The minutes a review takes two ways, the error rate and the review share."""
    with_list = read + decide
    problems = []
    if with_list >= alone:
        problems.append("the list does not shorten the review")
    if not reviewed:
        problems.append("a sample of zero leaves the error rate unknown")
    share = reviewed * with_list / 60.0 / week_hours if week_hours else 0.0
    if share > 0.5:
        problems.append("the review takes %.0f per cent of the week" % (share * 100))
    return {"alone": alone, "with_list": with_list, "error_rate": changed / reviewed if reviewed else 0.0,
            "share": share, "review_hours": reviewed * with_list / 60.0, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → a review record, tesseract" % SCAN)
    print("record    verdict %s, %d problems, %d fixes, checker %s"
          % (d["verdict"], len(d["problems"]), sum(1 for p in d["problems"] if p[2]), d["checker"]))
    print("external  %s" % d["external"])
    problems = check(d)
    print("check     record %s" % ("passed — a permitted verdict, a named checker, an external check "
          "that ran, and a fix for every problem" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(ALONE, READ, DECIDE, REVIEWED, CHANGED, WEEK_HOURS)
    print("money     %.0f minutes by hand and %.0f with the list (%.0f to read it, %.0f to decide)"
          % (m["alone"], m["with_list"], READ, DECIDE))
    print("  error rate       %d of %d changed, %.0f per cent" % (CHANGED, REVIEWED, m["error_rate"] * 100))
    print("  review a week    %.1f hours for %d deliverables, %.0f per cent of the %.0f-hour week"
          % (m["review_hours"], REVIEWED, m["share"] * 100, WEEK_HOURS))
    print("check     money %s" % ("passed — the list shortens the reading, the sample is not zero, "
          "and the review fits the week" if not m["problems"]
          else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "verdict": d["verdict"], "checker": d["checker"],
                               "external": d["external"], "problems": d["problems"],
                               "minutes_by_hand": m["alone"], "minutes_with_list": m["with_list"],
                               "error_rate": m["error_rate"], "review_share": m["share"],
                               "issues": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

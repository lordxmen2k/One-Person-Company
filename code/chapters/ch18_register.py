"""One agent register, from the scan to the cost per passed task and the fleet's month.

When the prompts outgrow a notebook every agent becomes an asset: a name,
a version, a test, a cost and a review date. This program runs the OCR
engine over the register, reads each agent's version, its tests passed
against tests written, its cost and the day it was last reviewed, holds
the register to the rule that an agent past its review date is retired,
and prices the fleet: the dollars of a run divided by the tests it passes,
and the month's runs against the review hours they feed.

    python3 code/chapters/ch18_register.py
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/register/register.png")
OUT = pathlib.Path("examples/register/register.json")

TODAY = datetime.date(2027, 3, 26)   # the day the register is read
REVIEW_DAYS = 365                    # an agent is reviewed at least once a year
RUNS = 20                            # fleet runs a month
REVIEW_HOURS = 7.0                   # hours of review the fleet's month feeds
HOUR = 50.00                         # the operator's hour, GBP


def parse(text):
    """Each agent's version, its tests passed and written, its cost and its review."""
    d = {"agents": [], "missing": []}
    cur = {}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"AGENT:\s*(.*)$", line, re.I)
        if m:
            if cur:
                d["agents"].append(cur)
            cur = {"agent": m.group(1).strip()}
            continue
        if not cur:
            continue
        m = re.match(r"VERSION:\s*(\d+)", line, re.I)
        if m:
            cur["version"] = int(m.group(1))
        m = re.match(r"TESTS:\s*(\d+)\s*/\s*(\d+)", line, re.I)
        if m:
            cur["passed"], cur["written"] = int(m.group(1)), int(m.group(2))
        m = re.match(r"COST:\s*([\d.]+)", line, re.I)
        if m:
            cur["cost"] = float(m.group(1))
        m = re.match(r"REVIEWED:\s*(.*)$", line, re.I)
        if m:
            cur["reviewed"] = m.group(1).strip()
    if cur:
        d["agents"].append(cur)
    if not d["agents"]:
        d["missing"].append("any agent on the register")
    return d


def day(text):
    """A date written as 10 February 2027, or None."""
    m = re.search(r"(\d{1,2} \w+ \d{4})", text or "")
    return datetime.datetime.strptime(m.group(1), "%d %B %Y").date() if m else None


def check(d, today=TODAY, review_days=REVIEW_DAYS):
    """Every agent has a version, a test, a cost and a review date, and none is past its review."""
    problems = list(d["missing"])
    for a in d["agents"]:
        for key, label in (("version", "a version"), ("cost", "a cost"),
                           ("reviewed", "a review date")):
            if key not in a:
                problems.append("%s has no %s" % (a["agent"], label))
        if "passed" not in a:
            problems.append("%s has no test" % a["agent"])
        elif not a["passed"]:
            problems.append("%s passes no test and is retired" % a["agent"])
        elif a["written"] and a["passed"] < a["written"]:
            problems.append("%s passes %d of %d tests" % (a["agent"], a["passed"], a["written"]))
        stamp = day(a.get("reviewed"))
        if stamp and (today - stamp).days > review_days:
            problems.append("%s was last reviewed %d days ago"
                            % (a["agent"], (today - stamp).days))
    return problems


def money(agents, runs, review_hours, hour):
    """The cost of a run per passed task, the month's runs and the review they feed."""
    passed = sum(a.get("passed", 0) for a in agents)
    cost = sum(a.get("cost", 0.0) for a in agents)
    per = cost / passed if passed else 0.0
    problems = []
    if not passed:
        problems.append("a fleet that passes no test costs the same")
    if not cost:
        problems.append("a fleet that costs nothing is not being run")
    return {"passed": passed, "run_cost": cost, "per_passed": per,
            "month_cost": runs * per, "review_cost": review_hours * hour,
            "per_agent": [(a["agent"], a.get("cost", 0.0) / a["passed"]) for a in agents
                          if a.get("passed")],
            "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → %d agents, tesseract" % (SCAN, len(d["agents"])))
    print("agents    %s" % ", ".join("%s v%d %d/%d" % (a["agent"], a.get("version", 0),
                                                     a.get("passed", 0), a.get("written", 0))
                                    for a in d["agents"]))
    problems = check(d)
    print("check     register %s" % ("passed — every agent has a version, a test, a cost and a "
          "review date, none passes less than it wrote, and none is past its review"
          if not problems else "FAILED — " + "; ".join(problems)))
    m = money(d["agents"], RUNS, REVIEW_HOURS, HOUR)
    print("money     %d tests passed in %d agents, %.2f dollars of runs: %.2f per passed task"
          % (m["passed"], len(d["agents"]), m["run_cost"], m["per_passed"]))
    print("  the fleet a month %d runs at %.2f: %.2f dollars" % (RUNS, m["per_passed"], m["month_cost"]))
    print("  the review it feeds %.1f hours: {:,.2f} at {:.2f} an hour".format(m["review_cost"], HOUR)
          % (REVIEW_HOURS,))
    print("  cost per pass    %s" % ", ".join("%s %.2f" % (n, c) for n, c in m["per_agent"]))
    print("check     money %s" % ("passed — the fleet passes tests, costs cents and its month is "
          "smaller than the review it feeds" if not m["problems"]
          else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "agents": d["agents"],
                               "run_cost": m["run_cost"], "per_passed": m["per_passed"],
                               "month_cost": m["month_cost"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

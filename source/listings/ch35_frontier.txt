"""One probe record, from the scan to the rate, its lower limit and the re-probe date.

The frontier is a measured number with a sample and a date, and the number
in circulation is a 50th percentile on somebody else's suite. This program
runs the OCR engine over the firm's own probe record, reads the model, the
twenty runs and the mechanism of every failure, computes the pass rate and
the exact lower 95 per cent limit on it --- the arithmetic that stops a
clean twenty being read as 98 per cent --- and prices the probe: the runs,
the rework, the fee a failure costs and the day the next probe is due.

    python3 code/chapters/ch35_frontier.py

It needs tesseract on the PATH and the standard library. It writes
examples/frontier/probe.json.
"""

import datetime
import json
import math
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/frontier/probe.png")
OUT = pathlib.Path("examples/frontier/probe.json")

RUN_DAY = datetime.date(2027, 3, 19)   # the day the twenty were run
RUN_COST = 0.41         # what one run of the loop cost, in dollars
REWORK_HOURS = 2.0      # hours a failed task costs to put right
RATE = 45.00            # the operator's hour, GBP
FEE = 1200.00           # the fee of one task, GBP
DOUBLING = 3.61         # months, the measured doubling of the time horizon
CONF = 0.95             # the interval the lower limit is taken at


def lower(passed, n, conf=CONF):
    """The one-sided exact lower limit on a binomial rate: the p at which
    the chance of passing this many or more is the tail of the interval."""
    if passed <= 0:
        return 0.0
    alpha = (1.0 - conf) / 2.0     # the lower end of a two-sided interval

    def tail(p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i)
                   for i in range(passed, n + 1))

    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if tail(mid) > alpha:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2.0


def parse(text):
    """The model, the number of tasks, the threshold, the runs and the failures."""
    d = {"runs": [], "failures": [], "missing": []}
    for label, key, cast in (("MODEL", "model", str), ("TASKS", "tasks", int),
                             ("THRESHOLD", "threshold", float)):
        m = re.search(r"%s:\s*(.+)$" % label, text, re.I | re.M)
        if m:
            d[key] = cast(m.group(1).strip())
        else:
            d["missing"].append(label.lower())
    for line in text.splitlines():
        m = re.match(r"RUN:\s*(\d+)\s+(pass|fail)", line.strip(), re.I)
        if m:
            d["runs"].append((int(m.group(1)), m.group(2).lower()))
        m = re.match(r"FAIL:\s*(\d+),\s*(.+)$", line.strip(), re.I)
        if m:
            d["failures"].append((int(m.group(1)), m.group(2).strip()))
    if not d["runs"]:
        d["missing"].append("any run")
    return d


def check(d):
    """The record the chapter asks for: one verdict a task, the count the
    page states, and a named mechanism for every failure."""
    problems = []
    if len(d["runs"]) != d["tasks"]:
        problems.append("%d runs for %d tasks" % (len(d["runs"]), d["tasks"]))
    ids = [r[0] for r in d["runs"]]
    if len(set(ids)) != len(ids):
        problems.append("a task is run twice")
    failed = [r[0] for r in d["runs"] if r[1] == "fail"]
    named = dict(d["failures"])
    for t in failed:
        if not named.get(t):
            problems.append("%s failed with no mechanism written" % t)
    if not (0 < d["threshold"] <= 100):
        problems.append("the delegation line is not a percentage")
    return problems


def money(d):
    """The rate and its floor, the probe's cost, the rework, and the day the
    next probe is due."""
    n = len(d["runs"])
    passed = sum(1 for r in d["runs"] if r[1] == "pass")
    rate = passed / n if n else 0.0
    failed = n - passed
    probe = n * RUN_COST
    rework = REWORK_HOURS * RATE
    return {
        "passed": passed, "n": n, "rate": rate, "failed": failed,
        "lower": lower(passed, n), "twenty": lower(n, n),
        "nineteen": lower(n - 1, n), "eighteen": lower(n - 2, n),
        "probe": probe, "rework": rework, "failures_cost": failed * rework,
        "expected": rate * 0 + (1 - rate) * rework, "fee": FEE,
        "next": RUN_DAY + datetime.timedelta(days=round(DOUBLING * 30.4375)),
    }


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the record, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("record   {} on {}, {} runs, delegation line {:.0f} per cent"
          .format(d["tasks"], d["model"], len(d["runs"]), d["threshold"]))
    problems = check(d)
    print("check    record %s" % (
        "passed — every task has a verdict, the count matches the page and "
        "every failure has its mechanism" if not problems
        else "FAILED — " + "; ".join(problems)))

    m = money(d)
    print("money    {} of {}: {:.0f} per cent, the lower 95 per cent limit "
          "{:.0f} per cent".format(m["passed"], m["n"], 100 * m["rate"],
                                  100 * m["lower"]))
    print("  the floors        twenty of twenty {:.0f} per cent, nineteen "
          "{:.0f}, eighteen {:.0f}".format(100 * m["twenty"],
                                            100 * m["nineteen"],
                                            100 * m["eighteen"]))
    print("  the probe         {} runs at {:,.2f}: {:,.2f}".format(
        m["n"], RUN_COST, m["probe"]))
    print("  a failure         {:.1f} hours of rework at {:,.2f}: {:,.2f}; {} "
          "failures {:,.2f}".format(REWORK_HOURS, RATE, m["rework"],
                                    m["failed"], m["failures_cost"]))
    print("  the fee           {:,.2f} a task; at {:.0f} per cent a failure "
          "costs {:,.2f} a task".format(m["fee"], 100 * (1 - m["rate"]),
                                        m["expected"]))
    print("  re-probe          {:.2f} months on: {}".format(
        DOUBLING, m["next"].strftime("%-d %B %Y")))
    money_problems = []
    if m["twenty"] >= d["threshold"] / 100.0:
        money_problems.append("a probe of twenty can show the delegation line")
    if m["probe"] >= m["rework"]:
        money_problems.append("the probe costs more than a failure")
    print("check    money %s" % (
        "passed — {:.0f} per cent is below the {:.0f} per cent delegation line: "
        "the task is worked with a check, not delegated".format(
            100 * m["lower"], d["threshold"])
        if not money_problems else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN), "model": d["model"], "tasks": d["tasks"],
        "threshold": d["threshold"], "runs": d["runs"],
        "failures": d["failures"], "passed": m["passed"], "rate": m["rate"],
        "lower": m["lower"], "floor_twenty": m["twenty"],
        "floor_nineteen": m["nineteen"], "floor_eighteen": m["eighteen"],
        "probe_cost": m["probe"],
        "rework": m["rework"], "failures_cost": m["failures_cost"],
        "reprobe": str(m["next"]),
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()

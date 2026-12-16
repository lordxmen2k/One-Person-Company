"""One arrangement page, from the scan to the four holders and the review share.

The first recipe writes down which parts of the firm are genuinely
different and which are not. This program runs the OCR engine over the
arrangement page, reads the operator, what the firm sells, what the
agents do and what they never do, and the holder of each of the four
things an agent cannot hold --- the relationship, the judgement, the
provenance and the liability --- holds every holder to a person and not to
the agent, and works the number the chapter fixes: the review share of
the month and what it costs the firm's capacity.

    python3 code/chapters/ch01_firm.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/firm/arrangement.png")
OUT = pathlib.Path("examples/firm/arrangement.json")

ASSETS = ("relationship", "judgement", "provenance", "liability")
NOT_A_PERSON = ("the agent", "agent", "the model", "model", "the provider", "provider", "ai")
FEE = 1200.00       # the fee of one engagement, GBP


def parse(text):
    """The six lines of the arrangement, the four holders and the month's attention."""
    d = {"holders": {}, "missing": []}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"([A-Za-z]+):\s*(.*)$", line)
        if not m:
            continue
        key, value = m.group(1).lower(), m.group(2).strip()
        if key in ("operator", "sells", "agents", "never"):
            d[key] = value
        elif key in ASSETS:
            who, _, where = value.partition(",")
            d["holders"][key] = (who.strip().lower(), where.strip())
        elif key in ("desk", "review"):
            n = re.search(r"([\d.]+)", value)
            if n:
                d[key] = float(n.group(1))
        elif key == "tasks":
            n = re.search(r"(\d+)", value)
            if n:
                d["tasks"] = int(n.group(1))
    for key, label in (("operator", "the operator"), ("sells", "what the firm sells"),
                       ("agents", "what the agents do"), ("never", "the line never crossed"),
                       ("desk", "hours at the desk"), ("review", "hours checking"),
                       ("tasks", "tasks")):
        if not d.get(key):
            d["missing"].append(label)
    for key in ASSETS:
        if key not in d["holders"]:
            d["missing"].append("the holder of the %s" % key)
    return d


def check(d):
    """Each of the four assets has a person holding it, and the month is recorded."""
    problems = ["the arrangement has no %s" % m for m in d["missing"]]
    for key in ASSETS:
        who, where = d["holders"].get(key, ("", ""))
        if who in NOT_A_PERSON:
            problems.append("the %s is held by %s, and an agent cannot hold it" % (key, who))
        if who and not where:
            problems.append("the holder of the %s has no recorded place" % key)
    if d.get("review", 0.0) > d.get("desk", 0.0) > 0:
        problems.append("the hours checking are more than the hours at the desk")
    return problems


def money(desk, review, tasks, fee):
    """The review share, the hours a task takes and the month's capacity two ways."""
    share = review / desk if desk else 0.0
    producing = desk - review
    per_task = desk / tasks if tasks else 0.0
    without = desk / (producing / tasks) if tasks and producing else 0.0
    problems = []
    if not desk or not tasks:
        problems.append("a month with no hours or no tasks has no share to fix")
    if share > 0.9:
        problems.append("the review is %.0f per cent of the month" % (share * 100))
    return {"share": share, "per_task": per_task,
            "check_a_task": review / tasks if tasks else 0.0,
            "without": without, "capacity": tasks,
            "revenue": tasks * fee, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → the arrangement, tesseract" % SCAN)
    print("sells     %s; agents: %s" % (d.get("sells", ""), d.get("agents", "")))
    print("never     %s" % d.get("never", ""))
    print("holders   %s" % ", ".join("%s %s" % (k, d["holders"].get(k, ("", ""))[0])
                                     for k in ASSETS))
    problems = check(d)
    print("check     arrangement %s" % ("passed — every one of the four has a person holding it, "
          "with the place it is recorded, and the line never crossed is written" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(d.get("desk", 0.0), d.get("review", 0.0), d.get("tasks", 0), FEE)
    print("money     %.1f hours at the desk, %.1f checking: a review share of %.0f per cent"
          % (d.get("desk", 0.0), d.get("review", 0.0), m["share"] * 100))
    print("  a task            %d tasks in %.1f hours: %.1f hours each, %.1f of them checking"
          % (d.get("tasks", 0), d.get("desk", 0.0), m["per_task"], m["check_a_task"]))
    print("  the month         %.1f tasks at that share; %.1f if the check were free"
          % (m["capacity"], m["without"]))
    print("  the fee           {:,.2f} a month at {:,.2f} a task".format(m["revenue"], FEE))
    print("check     money %s" % ("passed — the share is under nine tenths of the month and the "
          "check costs the firm tasks" if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "operator": d.get("operator"),
                               "sells": d.get("sells"), "agents": d.get("agents"),
                               "never": d.get("never"), "holders": d["holders"],
                               "desk": d.get("desk"), "review": d.get("review"),
                               "tasks": d.get("tasks"), "review_share": m["share"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

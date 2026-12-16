"""One ledger printout, from the scan to the cost of the job and the attention it took.

The ledger is the file that says honestly where the owner's attention went
and what that attention produced. This program runs the OCR engine over
the printed ledger, reads each task's tokens and cost, the attention line
and the total, holds every row to the dated rate and the total to the sum
of the rows, and works the two numbers the chapter fixes: the review
share, and the fee over every hour at the desk against the fee over the
producing hours alone.

    python3 code/chapters/ch03_ledger.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/ledger/printout.png")
OUT = pathlib.Path("examples/ledger/printout.json")

RATE_IN = 2.00       # Claude Sonnet 5.5, per million tokens in
RATE_OUT = 10.00     # Claude Sonnet 5.5, per million tokens out
FEE = 1200.00        # the fee of the engagement the five tasks belong to, GBP


def parse(text):
    """The task rows, the attention line and the total."""
    d = {"tasks": [], "missing": []}
    cur = {}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"ATTENTION:\s*(.*)$", line, re.I)
        if m:
            body = m.group(1)
            n = re.search(r"([\d.]+)\s*hours at the desk", body)
            k = re.search(r"([\d.]+)\s*checking", body)
            t = re.search(r"(\d+)\s*tasks", body)
            d["desk"] = float(n.group(1)) if n else None
            d["review"] = float(k.group(1)) if k else None
            d["attended"] = int(t.group(1)) if t else None
            continue
        m = re.match(r"TOTAL:\s*([\d.]+)", line, re.I)
        if m:
            d["total"] = float(m.group(1))
            continue
        m = re.match(r"TASK:\s*(.*)$", line, re.I)
        if m:
            if cur:
                d["tasks"].append(cur)
            cur = {"task": m.group(1).strip()}
            continue
        if not cur:
            continue
        m = re.match(r"TOKENS:\s*([\d,]+)\s*in,\s*([\d,]+)\s*out", line, re.I)
        if m:
            cur["in"] = int(m.group(1).replace(",", ""))
            cur["out"] = int(m.group(2).replace(",", ""))
        m = re.match(r"COST:\s*([\d.]+)", line, re.I)
        if m:
            cur["cost"] = float(m.group(1))
        m = re.match(r"STEPS:\s*(\d+)", line, re.I)
        if m:
            cur["steps"] = int(m.group(1))
    if cur:
        d["tasks"].append(cur)
    for key, label in (("desk", "the attention line's hours"), ("review", "the hours checking"),
                       ("attended", "the attention line's tasks"), ("total", "the total")):
        if not d.get(key):
            d["missing"].append(label)
    if not d["tasks"]:
        d["missing"].append("any task row")
    return d


def check(d, rate_in=RATE_IN, rate_out=RATE_OUT):
    """Each row's cost is its tokens at the dated rate, the total is the sum, the tasks tie."""
    problems = list(d["missing"])
    summed = 0.0
    for t in d["tasks"]:
        if "in" not in t or "out" not in t or "cost" not in t:
            problems.append("%s has no tokens or no cost" % t["task"])
            continue
        due = t["in"] * rate_in / 1e6 + t["out"] * rate_out / 1e6
        if abs(due - t["cost"]) > 0.0000005:
            problems.append("%s costs %.6f and its tokens at %.2f and %.2f come to %.6f"
                            % (t["task"], t["cost"], rate_in, rate_out, due))
        summed += t["cost"]
    if d.get("total") and abs(summed - d["total"]) > 0.0000005:
        problems.append("the total %.6f is not the sum of the rows %.6f" % (d["total"], summed))
    if d.get("attended") and d["attended"] != len(d["tasks"]):
        problems.append("the attention line counts %d tasks and the file holds %d end rows"
                        % (d["attended"], len(d["tasks"])))
    return problems


def money(total, tasks, desk, review, fee):
    """The cost of the job, the fee over every hour at the desk, and the review share."""
    share = review / desk if desk else 0.0
    producing = desk - review
    problems = []
    if not total:
        problems.append("a job that cost nothing on a paid rate was not priced")
    if share > 0.9:
        problems.append("the review is %.0f per cent of the month" % (share * 100))
    return {"a_task": total / tasks if tasks else 0.0, "share": share,
            "hour": fee / desk if desk else 0.0,
            "producing_hour": fee / producing if producing else 0.0,
            "check_a_task": review / tasks if tasks else 0.0, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → %d task rows, tesseract" % (SCAN, len(d["tasks"])))
    print("rows      %s" % "; ".join("%s %d/%d %.6f" % (t["task"], t.get("in", 0), t.get("out", 0),
                                                       t.get("cost", 0.0)) for t in d["tasks"]))
    print("attention %.1f hours at the desk, %.1f checking, %d tasks"
          % (d.get("desk", 0.0), d.get("review", 0.0), d.get("attended", 0)))
    problems = check(d)
    print("check     ledger %s" % ("passed — every row's cost is its tokens at the dated rate, the "
          "total is the sum of the rows, and the tasks tie to the attention line" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(d.get("total", 0.0), len(d["tasks"]), d.get("desk", 0.0), d.get("review", 0.0), FEE)
    print("money     the five tasks cost %.6f: %.6f each at %.2f in and %.2f out"
          % (d.get("total", 0.0), m["a_task"], RATE_IN, RATE_OUT))
    print("  the job           {:,.2f} over {:.1f} hours at the desk: {:.2f} an hour"
          .format(FEE, d.get("desk", 0.0), m["hour"]))
    print("  producing alone   {:.2f} an hour, with the {:.1f} hours of checking left out"
          .format(m["producing_hour"], d.get("review", 0.0)))
    print("  review share      {:.1f} of {:.1f}: {:.0f} per cent, and {:.1f} hours a task"
          .format(d.get("review", 0.0), d.get("desk", 0.0), m["share"] * 100, m["check_a_task"]))
    print("check     money %s" % ("passed — the file is priced, and the check is a cost of the "
          "month rather than a line to remove" if not m["problems"]
          else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "tasks": d["tasks"], "desk": d.get("desk"),
                               "review": d.get("review"), "attended": d.get("attended"),
                               "total": d.get("total"), "review_share": m["share"],
                               "fee_an_hour": m["hour"], "problems": problems + m["problems"]},
                              indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

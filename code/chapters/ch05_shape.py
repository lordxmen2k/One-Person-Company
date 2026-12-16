"""One job screen, from the scan to which of the three tests fires.

Three cases make a one-person firm the wrong shape: work that can harm a
person before a check could catch it, work that needs a licensed
signature, and work whose exposure needs a pool. This program runs the
OCR engine over the job screen, reads each job's fee and its three facts
--- harm, signature, pool --- answers each job with the shape it needs,
refuses an answer that contradicts the facts, and counts what the screen
declines.

    python3 code/chapters/ch05_shape.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/shape/screen.png")
OUT = pathlib.Path("examples/shape/screen.json")

TESTS = ("harm", "signature", "pool")


def parse(text):
    """Each job's fee and its answer to the three tests."""
    d = {"jobs": [], "missing": []}
    cur = {}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"JOB:\s*(.*)$", line, re.I)
        if m:
            if cur:
                d["jobs"].append(cur)
            cur = {"job": m.group(1).strip()}
            continue
        if not cur:
            continue
        m = re.match(r"FEE:\s*([\d,]+(?:\.\d+)?)", line, re.I)
        if m:
            cur["fee"] = float(m.group(1).replace(",", ""))
        for name in TESTS:
            m = re.match(name + r":\s*(yes|no)\b", line, re.I)
            if m:
                cur[name] = m.group(1).lower() == "yes"
    if cur:
        d["jobs"].append(cur)
    if not d["jobs"]:
        d["missing"].append("any job on the screen")
    return d


def shape(job):
    """The answer for one job, from the closed list of three."""
    if job.get("pool"):
        return "past the pool"
    if job.get("signature"):
        return "a second signature"
    if job.get("harm"):
        return "safety-critical"
    return "in shape"


def check(d):
    """Every job has its fee and three answers, and no answer contradicts them."""
    problems = list(d["missing"])
    for job in d["jobs"]:
        for key in ("fee",) + TESTS:
            if key not in job:
                problems.append("%s has no %s" % (job.get("job", "a job"), key))
        answer = job.get("shape", shape(job))
        if answer == "in shape" and any(job.get(t) for t in TESTS):
            problems.append("%s is called in shape with a test firing" % job["job"])
        if answer != "in shape" and not any(job.get(t) for t in TESTS):
            problems.append("%s is called %s with no test firing" % (job["job"], answer))
    return problems


def money(jobs):
    """What the screen takes and what it declines or reshapes."""
    taken = [j for j in jobs if shape(j) == "in shape"]
    out = [j for j in jobs if shape(j) != "in shape"]
    fees_taken = sum(j.get("fee", 0.0) for j in taken)
    fees_out = sum(j.get("fee", 0.0) for j in out)
    total = fees_taken + fees_out
    problems = []
    if not jobs:
        problems.append("a screen with no jobs answers nothing")
    if not taken:
        problems.append("every job on the screen is out of shape, and the trade is not being sold")
    return {"taken": fees_taken, "out": fees_out, "total": total,
            "share_out": fees_out / total if total else 0.0,
            "largest": max((j.get("fee", 0.0) for j in out), default=0.0),
            "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → %d jobs on the screen, tesseract" % (SCAN, len(d["jobs"])))
    for job in d["jobs"]:
        print("job       %-42s %8.2f  %s" % (job["job"], job.get("fee", 0.0), shape(job)))
    problems = check(d)
    print("check     screen %s" % ("passed — every job carries its fee and its three answers, and "
          "no answer contradicts the facts" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(d["jobs"])
    print("money     in shape: {:,.2f} of {:,.2f} on the desk: {:.0f} per cent of the pipeline"
          .format(m["taken"], m["total"], 100 - m["share_out"] * 100))
    print("  declined or reshaped  {:,.2f}; the largest {:,.2f}"
          .format(m["out"], m["largest"]))
    print("check     money %s" % ("passed — the screen keeps the work the shape can do and names "
          "the work it cannot" if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN),
                               "jobs": [{"job": j["job"], "fee": j.get("fee"),
                                         "shape": shape(j)} for j in d["jobs"]],
                               "taken": m["taken"], "out": m["out"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

"""One exam paper, from the scan to the marking load.

A tutoring business marks papers every week. This program runs the OCR
engine over an exam paper, takes the questions and their marks out of the
text, checks that the marks add to the total the paper states and that the
time allowed is at least a minute a mark, and then prices the marking: the
minutes a script takes by hand and with an agent's first pass, the hours a
class costs, the students a term the operator can carry, and the margin.

    python3 code/chapters/ch23_education.py

It needs tesseract on the PATH and the standard library. It writes
examples/education/paper.json.
"""

import datetime
import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/education/paper.png")
OUT = pathlib.Path("examples/education/paper.json")

STUDENTS = 24         # scripts in a class
FEE = 90.00           # the fee per student for the term, GBP
TERM_HOURS = 90       # hours of marking the operator can sell in a term
HAND, DRAFT, REVIEW = 24, 6, 10   # minutes a script: by hand, first pass, reviewed
COST = 0.02           # what the ledger says one script's first pass costs, GBP


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The paper's marks, total and time, or the labels that could not be read."""
    p = {"questions": [], "missing": []}
    for line in text.splitlines():
        m = re.match(r"^\s*(\d+)\.\s+(.*)\((\d+)\)\s*$", line)
        if m:
            p["questions"].append((int(m.group(1)), m.group(2).strip(),
                                   int(m.group(3))))
    if not p["questions"]:
        p["missing"].append("questions")
    m = re.search(r"Total marks:\s*(\d+)", text, re.I)
    p["total"] = int(m.group(1)) if m else None
    if p["total"] is None:
        p["missing"].append("total marks")
    m = re.search(r"Time allowed:\s*(\d+)\s*minutes", text, re.I)
    p["minutes"] = int(m.group(1)) if m else None
    if p["minutes"] is None:
        p["missing"].append("time allowed")
    return p


def check_paper(p):
    """What a marked paper must satisfy: the marks add to the stated total,
    the numbering runs without gaps, and the time is a minute a mark or more."""
    problems = []
    numbers = [q[0] for q in p["questions"]]
    if numbers != list(range(1, len(numbers) + 1)):
        problems.append("the question numbers are not 1 to %d" % len(numbers))
    marks = sum(q[2] for q in p["questions"])
    if marks != p["total"]:
        problems.append("the marks add to %d, the paper states %d"
                        % (marks, p["total"]))
    if p["minutes"] < p["total"]:
        problems.append("the time allowed is less than a minute a mark")
    return problems


def priced(students, fee, term_hours, cost):
    """Hours and money for a class, by hand and with an agent first pass."""
    hand = students * HAND
    with_it = students * (DRAFT + REVIEW)
    classes = term_hours * 60.0 / hand, term_hours * 60.0 / with_it
    return {"hand": hand, "with_it": with_it, "drafted": students * DRAFT,
            "reviewed": students * REVIEW,
            "classes": classes,
            "margin": (classes[0] * students * fee - students * cost,
                       classes[1] * students * fee - students * cost),
            "per_hour": (students * fee / (hand / 60.0),
                         students * fee / (with_it / 60.0)),
            "problems": [] if REVIEW > 0 and with_it <= hand else
                        ["a script has no review, or costs more time"]}


def main():
    text = ocr(SCAN)
    p = parse(text)
    print("scan       %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if p["missing"]:
        print("check      FAILED — the paper did not yield: %s"
              % ", ".join(p["missing"]))
        raise SystemExit(1)
    title = text.strip().splitlines()[0]
    print("paper      %s — %s" % (title.strip(), "minutes %d" % p["minutes"]))
    print("questions  %d, marks %s, total %d"
          % (len(p["questions"]), " ".join(str(q[2]) for q in p["questions"]),
             p["total"]))
    problems = check_paper(p)
    print("check      paper %s" % ("passed — the marks add to the stated total, "
          "the numbering runs without a gap, and the time is a minute a mark or more"
          if not problems else "FAILED — " + "; ".join(problems)))
    m = priced(STUDENTS, FEE, TERM_HOURS, COST)
    print("marking    one script: %d minutes by hand, %d with a draft (%d drafted, %d reviewed)"
          % (HAND, DRAFT + REVIEW, DRAFT, REVIEW))
    print("  hours a class     %.1f → %.1f at %d scripts"
          % (m["hand"] / 60.0, m["with_it"] / 60.0, STUDENTS))
    print("  classes a term    %.1f → %.1f at %d sellable hours"
          % (m["classes"][0], m["classes"][1], TERM_HOURS))
    print("  fee per hour     {:>7,.2f} → {:>7,.2f}".format(*m["per_hour"]))
    print("  margin a term  {:>10,.2f} → {:>10,.2f}".format(*m["margin"]))
    print("check      marking %s" % ("passed — every script is reviewed and the "
          "class is no longer than it was" if not m["problems"]
          else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "questions": len(p["questions"]), "total": p["total"],
        "minutes": p["minutes"], "students": STUDENTS, "fee": FEE,
        "hours_a_class": {"hand": m["hand"] / 60.0, "with_a_draft": m["with_it"] / 60.0},
        "classes_a_term": list(m["classes"]), "problems": problems + m["problems"],
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote      %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

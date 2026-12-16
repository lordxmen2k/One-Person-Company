"""One candidate's CV, from the scan to the shortlist and the fee.

An agency receives CVs as scans. This program runs the OCR engine over
one CV, takes the name, the experience rows, the skills and the profile
out of the text, computes the years the rows add up to, checks the rows
for overlapping dates, and scores the candidate against a specification:
the years asked for and the skills named. Then it prices the desk's work:
hours a shortlist takes by hand and with a draft, and the fee a placement
pays at a salary.

    python3 code/chapters/ch27_recruitment.py

It needs tesseract on the PATH and the standard library. It writes
examples/recruitment/cv.json.
"""

import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/recruitment/cv.png")
OUT = pathlib.Path("examples/recruitment/cv.json")

SPEC = {"title": "operations supervisor", "years": 5,
        "skills": ["stock systems", "rota planning", "forklift"]}
SALARY = 48000.00     # the role's salary, GBP
FEE_PCT = 15.0        # the agency's fee, per cent of the salary
HAND, DRAFT, REVIEW = 210, 25, 45   # minutes a shortlist: by hand, drafted, reviewed
PLACEMENTS_YEAR = 12


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The name, the experience rows and the skills, or what was not read."""
    d = {"rows": [], "skills": [], "missing": []}
    lines = [l.rstrip() for l in text.splitlines() if l.strip()]
    d["name"] = lines[1].strip() if len(lines) > 1 else ""
    for line in lines:
        m = re.match(r"^\s*(\d{4})\s*[-–]\s*(present|\d{4})\s+(.+)$", line, re.I)
        if m:
            d["rows"].append((int(m.group(1)),
                              2027 if m.group(2).lower() == "present" else int(m.group(2)),
                              m.group(3).strip()))
    if not d["rows"]:
        d["missing"].append("experience")
    m = re.search(r"^SKILLS\s*\n(.+)$", text, re.M)
    if m:
        d["skills"] = [s.strip().lower() for s in m.group(1).split(",") if s.strip()]
    else:
        d["missing"].append("skills")
    if not d["name"]:
        d["missing"].append("name")
    return d


def years(rows):
    """The years the experience rows add up to, and any overlap between them."""
    total, problems = 0, []
    span = sorted((a, b) for a, b, _ in rows)
    for i, (a, b) in enumerate(span):
        if b <= a:
            problems.append("a row ends before it starts: %d to %d" % (a, b))
        total += b - a
        if i and a < span[i - 1][1]:
            problems.append("rows overlap between %d and %d" % (a, span[i - 1][1]))
    return total, problems


def score(d, spec, total):
    """The years and the skills the candidate brings to the specification."""
    hits = [s for s in spec["skills"] if any(s in k for k in d["skills"])]
    return {"total": total, "years_ok": total >= spec["years"],
            "hits": hits, "skills_ok": len(hits) >= 2}


def priced(placements, salary, pct, cost, month_hours=80):
    """The fee a placement pays and the hours a shortlist takes."""
    fee = salary * pct / 100.0
    with_it = DRAFT + REVIEW
    return {"fee": fee, "hours_hand": HAND / 60.0, "hours_draft": with_it / 60.0,
            "shortlists_month": month_hours * 60.0 / HAND,
            "shortlists_draft": month_hours * 60.0 / with_it,
            "fee_year": fee * placements,
            "problems": [] if REVIEW > 0 and with_it <= HAND else
                        ["a draft has no review, or costs more time"]}


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan        %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check       FAILED — the CV did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    total, problems = years(d["rows"])
    print("candidate   %s — %d experience rows, %d years" % (d["name"], len(d["rows"]), total))
    print("skills      %s" % ", ".join(d["skills"]))
    s = score(d, SPEC, total)
    print("spec        %s, %d years and 2 of %d skills"
          % (SPEC["title"], SPEC["years"], len(SPEC["skills"])))
    print("check       dates %s" % ("passed — the rows run forward and do not overlap"
                                   if not problems else "FAILED — " + "; ".join(problems)))
    print("match       %s — %d years against %d asked, %d of %d skills (%s)"
          % ("shortlist" if s["years_ok"] and s["skills_ok"] else "not this role",
             total, SPEC["years"], len(s["hits"]), len(SPEC["skills"]),
             ", ".join(s["hits"])))
    p = priced(PLACEMENTS_YEAR, SALARY, FEE_PCT, 0.05)
    print("fee         %.2f at %.0f per cent of %.2f, %d placements a year = %.2f"
          % (p["fee"], FEE_PCT, SALARY, PLACEMENTS_YEAR, p["fee_year"]))
    print("  shortlist       %.1f hours by hand, %.1f with a draft (%d drafted, %d reviewed)"
          % (p["hours_hand"], p["hours_draft"], DRAFT, REVIEW))
    print("  shortlists a month  %.1f → %.1f at 80 sellable hours"
          % (p["shortlists_month"], p["shortlists_draft"]))
    print("check       price %s" % ("passed — every draft is reviewed and the shortlist "
          "is no longer than it was" if not p["problems"]
          else "FAILED — " + "; ".join(p["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "name": d["name"], "rows": [list(r) for r in d["rows"]],
        "years": total, "skills": d["skills"], "spec": SPEC,
        "score": s, "fee": p["fee"], "fee_year": p["fee_year"],
        "problems": problems + p["problems"],
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote       %s" % OUT)
    raise SystemExit(1 if problems or p["problems"] else 0)


if __name__ == "__main__":
    main()

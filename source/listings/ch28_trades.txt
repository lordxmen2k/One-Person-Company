"""One schedule of works, from the scan to the quote and its margin.

A builder's estimate starts from a schedule of works, usually a scan of a
printed or photographed page. This program runs the OCR engine over it,
takes each line's quantity, rate and amount, checks that every line is
quantity times rate and that the lines add to the total the schedule
states, takes the day rate and the days, and works the margin: the
quote, the labour at the day rate, the materials share, and the hours an
estimate takes by hand and with a draft.

    python3 code/chapters/ch28_trades.py

It needs tesseract on the PATH and the standard library. It writes
examples/trades/quote.json.
"""

import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/trades/schedule.png")
OUT = pathlib.Path("examples/trades/quote.json")

MATERIAL_SHARE = 0.45   # the share of the schedule's amount that is materials
HAND, DRAFT, REVIEW = 210, 20, 40    # minutes an estimate: by hand, drafted, reviewed
ESTIMATES_MONTH = 10    # estimates the operator prices in a month
WIN_RATE = 0.25         # the share of estimates that become jobs


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The schedule's lines, its total, and the day rate and days."""
    d = {"lines": [], "missing": []}
    for line in text.splitlines():
        m = re.match(r"^(.+?)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s*$", line.strip())
        if m and not m.group(1).strip().startswith("ITEM"):
            d["lines"].append((m.group(1).strip(), int(m.group(2)),
                               float(m.group(3)), float(m.group(4))))
    if not d["lines"]:
        d["missing"].append("lines")
    m = re.search(r"TOTAL\s+([\d.]+)", text)
    d["total"] = float(m.group(1)) if m else None
    if d["total"] is None:
        d["missing"].append("total")
    m = re.search(r"Day rate\s+([\d.]+)\s+days\s+(\d+)", text)
    if m:
        d["day_rate"], d["days"] = float(m.group(1)), int(m.group(2))
    else:
        d["day_rate"], d["days"] = None, None
        d["missing"].append("day rate and days")
    m = re.search(r"Date:\s*\d{1,2}\s+\w+\s+\d{4}", text)
    d["dated"] = bool(m)
    if not d["dated"]:
        d["missing"].append("date")
    return d


def check_schedule(d):
    """Every line is quantity times rate, and the lines add to the total."""
    problems = []
    for name, qty, rate, amount in d["lines"]:
        if abs(qty * rate - amount) > 0.005:
            problems.append("%s: %d at %.2f is %.2f, not %.2f"
                            % (name, qty, rate, qty * rate, amount))
    lines = sum(l[3] for l in d["lines"])
    if abs(lines - d["total"]) > 0.005:
        problems.append("the lines add to %.2f, the schedule states %.2f"
                        % (lines, d["total"]))
    labour = d["day_rate"] * d["days"]
    if labour >= d["total"]:
        problems.append("labour is the whole of the quote or more")
    if d["total"] * MATERIAL_SHARE + labour >= d["total"]:
        problems.append("materials and labour are the whole of the quote or more")
    return problems


def margin(d):
    """Materials, labour and margin on the schedule as quoted."""
    materials = d["total"] * MATERIAL_SHARE
    labour = d["day_rate"] * d["days"]
    return {"materials": materials, "labour": labour,
            "margin": d["total"] - materials - labour}


def priced(estimates, win, hand, draft, review, month_hours=40):
    """Estimates a month that turn into jobs, by hand and with a draft."""
    with_it = draft + review
    return {"hand": hand / 60.0, "with_it": with_it / 60.0,
            "estimates": (month_hours * 60.0 / hand, month_hours * 60.0 / with_it),
            "jobs": estimates * win,
            "problems": [] if review > 0 and with_it <= hand else
                        ["a draft has no review, or costs more time"]}


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan        %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check       FAILED — the schedule did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("schedule    %d lines, total %.2f, day rate %.2f for %d days"
          % (len(d["lines"]), d["total"], d["day_rate"], d["days"]))
    problems = check_schedule(d)
    print("check       schedule %s" % ("passed — every line is quantity times rate, "
          "the lines add to the total, and the quote covers materials and labour"
          if not problems else "FAILED — " + "; ".join(problems)))
    m = margin(d)
    print("margin      materials %.2f, labour %.2f, margin %.2f (%.0f per cent)"
          % (m["materials"], m["labour"], m["margin"], 100.0 * m["margin"] / d["total"]))
    p = priced(ESTIMATES_MONTH, WIN_RATE, HAND, DRAFT, REVIEW)
    print("estimates   %d minutes by hand, %d with a draft (%d drafted, %d reviewed)"
          % (HAND, DRAFT + REVIEW, DRAFT, REVIEW))
    print("  estimates a month        %.1f → %.1f at 40 sellable hours"
          % p["estimates"])
    print("  jobs a month at %d per cent %.1f" % (WIN_RATE * 100, p["jobs"]))
    print("  margin a month at this job  %.2f" % (m["margin"] * p["jobs"]))
    print("check       price %s" % ("passed — every draft is reviewed and the estimate "
          "is no longer than it was" if not p["problems"]
          else "FAILED — " + "; ".join(p["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "lines": [list(l) for l in d["lines"]],
        "total": d["total"], "day_rate": d["day_rate"], "days": d["days"],
        "margin": m, "estimates_a_month": list(p["estimates"]),
        "problems": problems + p["problems"],
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote       %s" % OUT)
    raise SystemExit(1 if problems or p["problems"] else 0)


if __name__ == "__main__":
    main()

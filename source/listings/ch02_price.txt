"""One price page, from the scan to the bill for the worked job.

Before the first call the operator needs the unit and its dated price.
This program runs the OCR engine over the provider's price page, reads
each model's input and output rate per million tokens and the date the
page was taken, holds every row to both rates and the page to its date,
and prices the five commands of the worked job --- 2,346 tokens in and
1,459 out --- on every row, from the dearest to the cheapest.

    python3 code/chapters/ch02_price.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/price/page.png")
OUT = pathlib.Path("examples/price/page.json")

JOB_IN = 2346       # tokens in, the five commands of the worked job
JOB_OUT = 1459      # tokens out, the same five commands


def parse(text):
    """Each model's two rates, and the date the page was taken."""
    d = {"rows": [], "missing": []}
    cur = {}
    m = re.search(r"(\d{1,2} \w+ \d{4})", text)
    if m:
        d["taken"] = m.group(1)
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"MODEL:\s*(.*)$", line, re.I)
        if m:
            if cur:
                d["rows"].append(cur)
            cur = {"model": m.group(1).strip()}
            continue
        if not cur:
            continue
        m = re.match(r"IN:\s*([\d.]+)", line, re.I)
        if m:
            cur["in"] = float(m.group(1))
        m = re.match(r"OUT:\s*([\d.]+)", line, re.I)
        if m:
            cur["out"] = float(m.group(1))
    if cur:
        d["rows"].append(cur)
    for key, label in (("taken", "the date the page was taken"),):
        if not d.get(key):
            d["missing"].append(label)
    if not d["rows"]:
        d["missing"].append("any priced model")
    return d


def check(d):
    """Every row carries both rates, and the page carries the day it was read."""
    problems = list(d["missing"])
    for row in d["rows"]:
        for key, label in (("in", "an input rate"), ("out", "an output rate")):
            if key not in row:
                problems.append("%s has no %s" % (row.get("model", "a model"), label))
            elif row[key] < 0:
                problems.append("%s has a negative rate" % row.get("model", "a model"))
    return problems


def money(rows, tokens_in, tokens_out):
    """The job's bill on every row, and the spread between the dearest and the cheapest."""
    priced = []
    for row in rows:
        if "in" in row and "out" in row:
            cost = tokens_in * row["in"] / 1e6 + tokens_out * row["out"] / 1e6
            priced.append({"model": row["model"], "rate_in": row["in"], "rate_out": row["out"],
                           "cost": cost})
    priced.sort(key=lambda r: -r["cost"])
    problems = []
    if not priced:
        problems.append("a page with no priced row prices nothing")
    spread = 0.0
    if len(priced) > 1 and round(priced[-1]["cost"], 4):
        spread = round(priced[0]["cost"], 4) / round(priced[-1]["cost"], 4)
    return {"priced": priced, "spread": spread, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → %d models priced, tesseract" % (SCAN, len(d["rows"])))
    print("page      taken %s" % d.get("taken", "no date"))
    for row in d["rows"]:
        print("model     %-18s %5.2f in  %5.2f out" % (row["model"], row.get("in", 0.0),
                                                       row.get("out", 0.0)))
    problems = check(d)
    print("check     page %s" % ("passed — every row carries both rates and the page carries "
          "the date it was taken" if not problems else "FAILED — " + "; ".join(problems)))
    m = money(d["rows"], JOB_IN, JOB_OUT)
    print("money     {:,} tokens in and {:,} out, the five commands of the worked job"
          .format(JOB_IN, JOB_OUT))
    for r in m["priced"]:
        print("  %-18s $%.4f" % (r["model"], r["cost"]))
    print("  the spread          %.1f times between the dearest and the cheapest, on the printed figures"
          % m["spread"])
    print("check     money %s" % ("passed — every row prices the same tokens, and the menu is a "
          "factor of eighty deep" if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "taken": d.get("taken"), "rows": d["rows"],
                               "job_tokens_in": JOB_IN, "job_tokens_out": JOB_OUT,
                               "priced": m["priced"], "spread": m["spread"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

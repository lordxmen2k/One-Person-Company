"""One provenance record, from the scan to the checker it names and the dispute it prices.

The record has to exist as a file before the question arrives. This
program runs the OCR engine over the provenance record, reads the task,
the inputs, the model and its date, the tool calls, the checker and the
date, holds the five fields to the rule that fails when nobody is named
as having checked the work, and prices the record: the minutes it takes
to write, the hours it costs a month and how many records one reworked
dispute would have paid for.

    python3 code/chapters/ch14_record.py
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/record/provenance.png")
OUT = pathlib.Path("examples/record/provenance.json")

MINUTES = 10.0      # minutes to write the five fields at the end of a run
HOUR = 50.00        # the operator's hour, GBP
RECORDS = 12        # records a month
DISPUTE = 5.0       # hours to reconstruct and rework one disputed deliverable
ROLES = ("the team", "team", "staff", "the firm", "the model", "ai", "claude")


def parse(text):
    """The five fields, the date, the model and the lists of inputs and tool calls."""
    d = {"inputs": [], "tools": [], "missing": []}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"Task:\s*(.*)$", line, re.I)
        if m:
            d["task"] = m.group(1).strip()
        m = re.match(r"Input:\s*(.*)$", line, re.I)
        if m:
            d["inputs"].append(m.group(1).strip())
        m = re.match(r"Tool call:\s*(.*)$", line, re.I)
        if m:
            d["tools"].append(m.group(1).strip())
        m = re.match(r"Model:\s*(.*)$", line, re.I)
        if m:
            d["model"] = m.group(1).strip()
        m = re.match(r"Checked by:\s*(.*)$", line, re.I)
        if m:
            d["checked_by"] = m.group(1).strip()
        m = re.match(r"Date:\s*(.*)$", line, re.I)
        if m:
            d["date"] = m.group(1).strip()
    for key, label in (("task", "task"), ("inputs", "inputs"), ("model", "model"),
                       ("tools", "tool calls"), ("checked_by", "checked by")):
        if not d.get(key):
            d["missing"].append(label)
    return d


def check(d):
    """Five fields filled, a natural person as checker, a model with a date, a date on the record."""
    problems = ["the record has no %s" % m for m in d["missing"]]
    who = d.get("checked_by", "").strip().lower()
    if who and who in ROLES:
        problems.append("the checker is %s, which is a role and not a person" % d["checked_by"])
    if d.get("model") and not re.search(r"\d{4}", d["model"]):
        problems.append("the model carries no version or date")
    if not d.get("date"):
        problems.append("the record carries no date")
    else:
        try:
            datetime.datetime.strptime(d["date"], "%d %B %Y")
        except ValueError:
            problems.append("the date %s does not read as a date" % d["date"])
    return problems


def money(minutes, hour, records, dispute):
    """The record's minutes, its hours a month, and the dispute it would have paid for."""
    cost = minutes / 60.0 * hour
    problems = []
    if not minutes:
        problems.append("a record that takes no minutes was not written")
    if not cost:
        problems.append("a record with no cost is a record not kept")
    return {"cost": cost, "hours": records * minutes / 60.0,
            "dispute": dispute * hour, "paid_for": (dispute * hour) / cost if cost else 0.0,
            "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → a provenance record, tesseract" % SCAN)
    print("record    %s; %d inputs, %d tool calls, model %s"
          % (d.get("task", ""), len(d["inputs"]), len(d["tools"]), d.get("model", "")))
    print("checker   %s, on %s" % (d.get("checked_by", ""), d.get("date", "")))
    problems = check(d)
    print("check     record %s" % ("passed — the five fields are filled, the checker is a natural "
          "person, and the model is dated" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(MINUTES, HOUR, RECORDS, DISPUTE)
    print("money     the record is %.0f minutes a deliverable, %.2f at %.2f an hour"
          % (MINUTES, m["cost"], HOUR))
    print("  %d records a month  %.1f hours of the month" % (RECORDS, m["hours"]))
    print("  one dispute reworked  %.1f hours: {:,.2f}; the records pay for {:.0f} of them"
          .format(m["dispute"], m["paid_for"]) % (DISPUTE,))
    print("check     money %s" % ("passed — the record is written at the time and its cost is "
          "the operator's minutes" if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "task": d.get("task"), "inputs": d["inputs"],
                               "model": d.get("model"), "tool_calls": d["tools"],
                               "checked_by": d.get("checked_by"), "date": d.get("date"),
                               "cost": m["cost"], "hours_a_month": m["hours"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

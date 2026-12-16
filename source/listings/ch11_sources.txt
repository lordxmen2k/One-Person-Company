"""One source list, from the scan to the trace time a research brief costs.

A finding with no source is not a finding, and a finding on a source the
repository does not hold may be cited and may not be quoted. This program
runs the OCR engine over the source list, reads each source's file, title,
issuer, date and whether the full text is held, checks that every source
carries its four fields and that some are held, and prices the memo: the
minutes five findings take to read by hand against the minutes they take
to trace from a brief, and the memos the month then holds.

    python3 code/chapters/ch11_sources.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/research/corpus.png")
OUT = pathlib.Path("examples/research/corpus.json")

FINDINGS = 5        # findings in the brief on the worked question
READ = 35           # minutes to read and note one finding by hand
TRACE = 12          # minutes to trace one finding to the held text
WRITE = 120         # minutes to write the memo, the same either way
FEE = 900.00        # the fee of one memo, GBP
MONTH_HOURS = 60.0  # hours a month the operator gives to memos
FIELDS = ("file", "title", "issuer", "date")


def parse(text):
    """The source list's records, one per block of labelled lines."""
    d = {"sources": [], "missing": []}
    cur = {}
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"([A-Za-z]+):\s*(.*)$", line)
        if not m or m.group(1).lower() not in FIELDS + ("held",):
            continue
        key = m.group(1).lower()
        if key in cur:
            d["sources"].append(cur)
            cur = {}
        cur[key] = m.group(2).strip()
    if cur:
        d["sources"].append(cur)
    if not d["sources"]:
        d["missing"].append("any source on the list")
    d["held"] = [s for s in d["sources"] if s.get("held") == "yes"]
    d["unheld"] = [s for s in d["sources"] if s.get("held") != "yes"]
    return d


def check(d):
    """Every source has its four fields and a held flag, and the list holds full text."""
    problems = list(d["missing"])
    for s in d["sources"]:
        lost = [f for f in FIELDS if not s.get(f)]
        if lost:
            problems.append("%s has no %s" % (s.get("file", "a source"), ", ".join(lost)))
        if s.get("held") not in ("yes", "no"):
            problems.append("%s has no held flag" % s.get("file", "a source"))
    if not d["held"] and d["sources"]:
        problems.append("no source on the list is held as full text")
    return problems


def money(findings, read, trace, write, fee, month_hours):
    """Minutes a memo takes two ways, and the memos the month holds."""
    alone = findings * read + write
    brief = findings * trace + write
    problems = []
    if brief >= alone:
        problems.append("the brief does not shorten the memo")
    if not trace:
        problems.append("a brief with no trace is unchecked")
    minutes = month_hours * 60.0
    return {"alone": alone, "brief": brief, "read": findings * read,
            "trace": findings * trace, "write": write,
            "memos_alone": minutes / alone if alone else 0.0,
            "memos_brief": minutes / brief if brief else 0.0,
            "revenue_alone": (minutes / alone if alone else 0.0) * fee,
            "revenue_brief": (minutes / brief if brief else 0.0) * fee,
            "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → %d sources on the list, tesseract" % (SCAN, len(d["sources"])))
    print("corpus    %d held as text, %d cited and not held: a finding on the second may be "
          "cited and not quoted" % (len(d["held"]), len(d["unheld"])))
    problems = check(d)
    print("check     sources %s" % ("passed — every source has a file, a title, an issuer and a "
          "date, and %d are held as full text" % len(d["held"]) if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(FINDINGS, READ, TRACE, WRITE, FEE, MONTH_HOURS)
    print("money     %d findings a memo, %d minutes to trace one, %d to read one by hand"
          % (FINDINGS, TRACE, READ))
    print("  minutes          alone  brief")
    print("  read and note  %6d  %5d" % (m["read"], 0))
    print("  trace          %6d  %5d" % (0, m["trace"]))
    print("  write          %6d  %5d" % (m["write"], m["write"]))
    print("  total          %6d  %5d" % (m["alone"], m["brief"]))
    print("  memos a month  %6.1f  %5.1f at %.1f hours" % (m["memos_alone"], m["memos_brief"], MONTH_HOURS))
    print("  revenue a month {:,.2f} {:,.2f} at {:,.2f} a memo"
          .format(m["revenue_alone"], m["revenue_brief"], FEE))
    print("check     money %s" % ("passed — the brief shortens the memo and the trace is still "
          "the operator's" if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "sources": d["sources"],
                               "held": len(d["held"]), "unheld": len(d["unheld"]),
                               "minutes_alone": m["alone"], "minutes_brief": m["brief"],
                               "memos_a_month": m["memos_brief"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

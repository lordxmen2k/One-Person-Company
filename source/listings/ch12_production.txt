"""One draft return, from the scan to the criterion it has to pass and the minute it costs.

The body is the prose the client reads and the claims list is every claim
the body makes, each with its source. This program runs the OCR engine
over the return, reads the body's length and sections, the claims with
the source of each, the steps and the dollars spent, holds the return to
the acceptance criterion written before the draft existed, and prices the
draft: the minutes it takes by hand, the minutes the claims list takes to
check, and the cents a return costs in tokens.

    python3 code/chapters/ch12_production.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/production/return.png")
OUT = pathlib.Path("examples/production/return.json")

WORDS = 700         # the floor the acceptance criterion sets
SECTIONS = 4        # the sections the deliverable must have
CAP_STEPS = 3       # the cap on the loop
CAP_USD = 1.00      # the cap on the spend, USD
ALONE = 180.0       # minutes to write the body and the claims by hand
READ = 30.0         # minutes to read the return and fix what it got wrong
CHECK = 15.0        # minutes to check the claims list against the held text
HOUR = 50.00        # the operator's hour, GBP


def parse(text):
    """The body, the claims with their sources, the steps and the spend."""
    d = {"claims": [], "sources": {}, "missing": []}
    m = re.search(r"Body:\s*(\d+)\s*words,\s*(\d+)\s*sections", text)
    if m:
        d["words"], d["sections"] = int(m.group(1)), int(m.group(2))
    m = re.search(r"Steps:\s*(\d+)", text)
    if m:
        d["steps"] = int(m.group(1))
    m = re.search(r"Spent:\s*([\d.]+)", text)
    if m:
        d["spent"] = float(m.group(1))
    for line in text.splitlines():
        c = re.match(r"CLAIM\s+(\d+):\s*(.*)$", line.strip(), re.I)
        if c:
            d["claims"].append([int(c.group(1)), c.group(2).strip(), ""])
        s = re.match(r"SOURCE\s+(\d+):\s*(.*)$", line.strip(), re.I)
        if s:
            d["sources"][int(s.group(1))] = s.group(2).strip()
    for claim in d["claims"]:
        claim[2] = d["sources"].get(claim[0], "")
    for key in ("words", "sections", "steps", "spent"):
        if key not in d:
            d["missing"].append(key)
    if not d["claims"]:
        d["missing"].append("any claim")
    return d


def check(d):
    """The length, the sections, a source on every claim, the steps and the spend inside the cap."""
    problems = ["the return has no %s" % k for k in d["missing"]]
    if d.get("words", 0) < WORDS:
        problems.append("the body is %d words, under the %d the criterion sets" % (d.get("words", 0), WORDS))
    if d.get("sections", 0) != SECTIONS:
        problems.append("the body has %d sections, and the criterion asks for %d"
                        % (d.get("sections", 0), SECTIONS))
    unsourced = [c[1] for c in d["claims"] if not c[2]]
    if unsourced:
        problems.append("%d claims carry no source: %s" % (len(unsourced), unsourced[0]))
    if d.get("steps", 0) > CAP_STEPS:
        problems.append("the loop ran %d steps, past the cap of %d" % (d.get("steps", 0), CAP_STEPS))
    if d.get("spent", 0.0) > CAP_USD:
        problems.append("the run spent %.2f dollars, past the %.2f cap" % (d.get("spent", 0.0), CAP_USD))
    return problems


def money(alone, read, check_minutes, hour, spent, claims):
    """What a draft costs in minutes and in cents, two ways."""
    with_return = read + check_minutes
    problems = []
    if with_return >= alone:
        problems.append("the return does not shorten the draft")
    if not check_minutes:
        problems.append("a claims list that is never checked is the one cheap check given away")
    return {"alone": alone, "with_return": with_return,
            "cost_alone": alone / 60.0 * hour,
            "cost_return": with_return / 60.0 * hour,
            "minute_a_claim": check_minutes / claims if claims else 0.0,
            "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → a draft return, tesseract" % SCAN)
    print("return    %d words, %d sections, %d claims, %d steps, %.2f dollars"
          % (d.get("words", 0), d.get("sections", 0), len(d["claims"]), d.get("steps", 0), d.get("spent", 0.0)))
    problems = check(d)
    print("check     return %s" % ("passed — the body is over %d words in %d sections, %d claims each "
          "with a source, %d steps inside the cap and %.2f under the %.2f"
          % (WORDS, SECTIONS, len(d["claims"]), d.get("steps", 0), d.get("spent", 0.0), CAP_USD)
          if not problems else "FAILED — " + "; ".join(problems)))
    m = money(ALONE, READ, CHECK, HOUR, d.get("spent", 0.0), len(d["claims"]))
    print("money     a draft is %.0f minutes by hand and %.0f from a return (%.0f to read and fix, "
          "%.0f to check %d claims)" % (m["alone"], m["with_return"], READ, CHECK, len(d["claims"])))
    print("  cost a draft     %.2f by hand, %.2f with the return at %.2f an hour"
          % (m["cost_alone"], m["cost_return"], HOUR))
    print("  a claim          %.1f minutes to check, %.2f dollars of tokens for the whole draft"
          % (m["minute_a_claim"], d.get("spent", 0.0)))
    print("check     money %s" % ("passed — the return shortens the draft and the claims are checked"
          if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "words": d.get("words"), "sections": d.get("sections"),
                               "claims": d["claims"], "steps": d.get("steps"), "spent": d.get("spent"),
                               "minutes_by_hand": m["alone"], "minutes_with_return": m["with_return"],
                               "problems": problems + m["problems"]}, indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

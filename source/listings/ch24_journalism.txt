"""One press release, from the scan to the copy and its fee.

A newsroom's first task on a release is to separate what is quoted from
what is claimed. This program runs the OCR engine over the release, takes
the headline, the date, the quotations and the figures out of the text,
checks that the quotes close and that each figure is attributed, and then
prices the piece: minutes to write by hand and with a draft, the fee per
piece, pieces a month and the review share.

    python3 code/chapters/ch24_journalism.py

It needs tesseract on the PATH and the standard library. It writes
examples/journalism/release.json.
"""

import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/journalism/release.png")
OUT = pathlib.Path("examples/journalism/release.json")

FEE = 450.00          # the fee for the piece, GBP
MONTH_HOURS = 60      # hours a month the operator can sell
HAND, DRAFT, REVIEW = 240, 60, 90   # minutes: by hand, drafted, reviewed
COST = 0.04           # what the ledger says the drafting run costs, GBP


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The headline, the quotations and the statements of the release."""
    d = {"missing": []}
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    d["headline"] = next((l for l in lines if l.isupper() and len(l) > 12
                          and "RELEASE" not in l), "")
    if not d["headline"]:
        d["missing"].append("headline")
    if not re.search(r"\d{1,2} \w+ \d{4}", text):
        d["missing"].append("date")
    d["quotes"] = [a or b for a, b in
                   re.findall(r"“([^”]+)”|\"([^\"]+)\"", text)]
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    d["per_cent"] = re.findall(r"\d[\d,]*(?:\.\d+)?\s*per cent", text)
    d["statements"] = [s for s in sents if "per cent" in s]
    d["unattributed"] = [s for s in d["statements"]
                         if not re.search(r"\b(said|says|the company|according to)\b", s)]
    d["quotes_with_speaker"] = [s for s in sents
                                if re.search(r"“\w|\"\w", s)
                                and re.search(r"\b(said|says)\b", s)]
    return d


def check_release(d):
    """What a release must give a writer: quotations with a speaker, and
    every percentage attributed."""
    problems = []
    if not d["quotes"]:
        problems.append("the release carries no quotation")
    if len(d["quotes_with_speaker"]) < len(d["quotes"]):
        problems.append("a quotation has no speaker named beside it")
    if d["unattributed"]:
        problems.append("%d sentence(s) carry a percentage with no attribution"
                        % len(d["unattributed"]))
    return problems


def priced(month_hours, fee, cost):
    """Pieces a month and the margin, by hand and with a draft."""
    hand, with_it = HAND, DRAFT + REVIEW
    a, b = month_hours * 60.0 / hand, month_hours * 60.0 / with_it
    return {"hand": hand, "with_it": with_it, "drafted": DRAFT, "reviewed": REVIEW,
            "pieces": (a, b), "margin": (a * (fee - cost), b * (fee - cost)),
            "review_share": REVIEW / float(with_it),
            "problems": [] if REVIEW > 0 and with_it <= hand else
                        ["the draft has no review, or costs more time"]}


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan       %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check      FAILED — the release did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("headline   %s" % d["headline"])
    print("quotations %d with a speaker, statements with a percentage %d, unattributed %d"
          % (len(d["quotes"]), len(d["statements"]), len(d["unattributed"])))
    problems = check_release(d)
    print("check      release %s" % ("passed — every quotation has a speaker, and "
          "every percentage is attributed" if not problems
          else "FAILED — " + "; ".join(problems)))
    p = priced(MONTH_HOURS, FEE, COST)
    print("piece      fee %.2f, %d minutes by hand, %d with a draft (%d drafted, %d reviewed)"
          % (FEE, HAND, DRAFT + REVIEW, DRAFT, REVIEW))
    print("  pieces a month     %.1f → %.1f at %d sellable hours"
          % (p["pieces"][0], p["pieces"][1], MONTH_HOURS))
    print("  review share       %.0f per cent of the drafted piece"
          % (100.0 * p["review_share"]))
    print("  margin a month  {:>10,.2f} → {:>10,.2f}".format(*p["margin"]))
    print("check      price %s" % ("passed — the draft is reviewed and the piece "
          "is no longer than it was" if not p["problems"]
          else "FAILED — " + "; ".join(p["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "headline": d["headline"],
        "quotations": d["quotes"], "per_cent": d["per_cent"],
        "unattributed": len(d["unattributed"]),
        "minutes": {"hand": HAND, "with_a_draft": DRAFT + REVIEW},
        "pieces_a_month": list(p["pieces"]), "problems": problems + p["problems"],
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote      %s" % OUT)
    raise SystemExit(1 if problems or p["problems"] else 0)


if __name__ == "__main__":
    main()

"""One creative brief, from the scan to the quote.

A marketing client sends a brief as a page, usually photographed. This
program runs the OCR engine over it, takes the deliverables, the deadline,
the usage, the revisions and the budget out of the text, checks the brief
for the things a quote turns on (every deliverable known, the review
minutes present, the time in hand), and prices the job: minutes by hand,
minutes with an agent draft, the rate, the margin and the fee per item.

    python3 code/chapters/ch22_creative.py

It needs tesseract on the PATH and the standard library. It writes
examples/creative/quote.json.
"""

import datetime
import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/creative/brief.png")
OUT = pathlib.Path("examples/creative/quote.json")

# the rate card and the time each item takes: minutes by hand, drafted, reviewed
RATE_HOUR = 60.00
RATE_DAY = 450.00
ITEMS = {
    "social":  (45, 10, 15),
    "print":   (180, 40, 60),
    "hero":    (240, 60, 90),
}
COST = 0.10          # what the ledger says the drafting run costs, GBP


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The brief's numbers and dates, or the labels that could not be read."""
    b = {"missing": []}
    m = re.search(r"Received:\s*(\d{1,2} \w+ \d{4})", text)
    n = re.search(r"Deadline:\s*(\d{1,2} \w+ \d{4})", text)
    for key, found in (("received", m), ("deadline", n)):
        if found:
            b[key] = datetime.datetime.strptime(found.group(1), "%d %B %Y").date()
        else:
            b["missing"].append(key)
    m = re.search(r"DELIVERABLES:\s*(.+)", text)
    b["items"] = {}
    if m:
        for count, name in re.findall(r"(\d+)\s+([a-z ]+?)(?:,|$)", m.group(1).lower()):
            for kind in ITEMS:
                if kind in name:
                    b["items"][kind] = b["items"].get(kind, 0) + int(count)
    else:
        b["missing"].append("deliverables")
    m = re.search(r"USAGE:\s*(.+?),\s*(\d+)\s*months", text)
    b["usage"], b["months"] = (m.group(1).strip(), int(m.group(2))) if m else (None, None)
    m = re.search(r"REVISIONS:\s*(\d+)\s*rounds?", text)
    b["revisions"] = int(m.group(1)) if m else None
    m = re.search(r"BUDGET:\s*GBP\s*([\d,]+(?:\.\d{2})?)", text)
    b["budget"] = float(m.group(1).replace(",", "")) if m else None
    for key in ("usage", "months", "revisions", "budget"):
        if b[key] is None:
            b["missing"].append(key)
    return b


def working_days(start, end):
    """Weekdays between two dates, not counting the start day."""
    days, d = 0, start
    while d < end:
        d += datetime.timedelta(days=1)
        if d.weekday() < 5:
            days += 1
    return days


def check_brief(b):
    """What a quote turns on: every item is one the rate card knows, every
    drafted item is reviewed, and there are eleven working days to do it."""
    problems = []
    if not b["items"]:
        problems.append("no deliverable matched the rate card")
    for kind in b["items"]:
        hand, draft, review = ITEMS[kind]
        if review <= 0:
            problems.append("%s has no review minutes" % kind)
        if draft + review > hand:
            problems.append("%s takes longer with a draft than by hand" % kind)
    if b["received"] and b["deadline"] and working_days(b["received"], b["deadline"]) < 10:
        problems.append("fewer than ten working days between the brief and the deadline")
    return problems


def priced(b):
    """Minutes and money on the brief: by hand and with an agent draft."""
    hand = sum(c * ITEMS[k][0] for k, c in b["items"].items())
    drafted = sum(c * ITEMS[k][1] for k, c in b["items"].items())
    review = sum(c * ITEMS[k][2] for k, c in b["items"].items())
    with_it = drafted + review
    items = sum(b["items"].values())
    return {"hand": hand, "with_it": with_it, "drafted": drafted,
            "reviewed": review, "items": items,
            "cost": (hand / 60.0 * RATE_HOUR, with_it / 60.0 * RATE_HOUR + items * COST),
            "margin": (b["budget"] - hand / 60.0 * RATE_HOUR,
                       b["budget"] - with_it / 60.0 * RATE_HOUR - items * COST),
            "per_item": b["budget"] / items if items else 0.0}


def main():
    text = ocr(SCAN)
    b = parse(text)
    print("scan       %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if b["missing"]:
        print("check      FAILED — the brief did not yield: %s"
              % ", ".join(b["missing"]))
        raise SystemExit(1)
    print("brief      due %s, received %s, %d working days"
          % (b["deadline"].strftime("%-d %B %Y"), b["received"].strftime("%-d %B %Y"),
             working_days(b["received"], b["deadline"])))
    print("           " + ", ".join("%d %s" % (c, k) for k, c in sorted(b["items"].items())))
    print("           usage %s, %d months, %d revision rounds, budget %.2f"
          % (b["usage"], b["months"], b["revisions"], b["budget"]))
    problems = check_brief(b)
    print("check      brief %s" % ("passed — every item is on the rate card, "
          "every drafted item is reviewed, and there are ten working days or more"
          if not problems else "FAILED — " + "; ".join(problems)))
    p = priced(b)
    print("quote      rate %.2f an hour, %.2f a day, %.2f an item"
          % (RATE_HOUR, RATE_DAY, p["per_item"]))
    print("  minutes        %d by hand, %d with a draft (%d drafted, %d reviewed)"
          % (p["hand"], p["with_it"], p["drafted"], p["reviewed"]))
    print("  hours          %.1f → %.1f" % (p["hand"] / 60.0, p["with_it"] / 60.0))
    print("  time cost   {:>9,.2f} → {:>9,.2f}".format(*p["cost"]))
    print("  margin      {:>9,.2f} → {:>9,.2f}".format(*p["margin"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "received": str(b["received"]),
        "deadline": str(b["deadline"]), "items": b["items"],
        "usage": b["usage"], "months": b["months"],
        "revisions": b["revisions"], "budget": b["budget"],
        "minutes": {"hand": p["hand"], "with_a_draft": p["with_it"]},
        "margin": list(p["margin"]), "problems": problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote      %s" % OUT)
    raise SystemExit(1 if problems else 0)


if __name__ == "__main__":
    main()

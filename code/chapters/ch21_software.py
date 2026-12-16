"""One support ticket, from the scan to the patch and the price.

A client reports a bug as a ticket, usually as a screenshot. This program
runs the OCR engine over the ticket, takes the expected and the actual
figure out of the text, reproduces the fault against the current code,
runs the same test against the agent's patch, and prices the fix: minutes
by hand, minutes with a draft, the review that does not shrink, the fee
and the fixes a month.

    python3 code/chapters/ch21_software.py

It needs tesseract on the PATH and the standard library. It writes
examples/software/ticket.json.
"""

import csv
import importlib.util
import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/software/ticket.png")
LINES = pathlib.Path("examples/software/lines.csv")
BUGGY = pathlib.Path("examples/software/billing.py")
PATCH = pathlib.Path("examples/software/billing_fix.py")
OUT = pathlib.Path("examples/software/ticket.json")

FEE = 350.00          # fee for the fix, GBP
MONTH_HOURS = 30      # hours a month the operator can sell
HAND, DRAFT, REVIEW = 90, 20, 30   # minutes: by hand, drafted, reviewed
COST = 0.05           # what the ledger says the drafting run cost


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The ticket's number, title and the two figures it names."""
    t = {"missing": []}
    m = re.search(r"TICKET\s+(\d+)", text)
    t["number"] = m.group(1) if m else None
    m = re.search(r"EXPECTED:\s*([\d.]+)", text, re.I)
    t["expected"] = float(m.group(1)) if m else None
    m = re.search(r"ACTUAL:\s*([\d.]+)", text, re.I)
    t["actual"] = float(m.group(1)) if m else None
    m = re.search(r"^([A-Z][A-Z ,'-]{10,})$", text, re.M)
    t["title"] = m.group(1).strip() if m else ""
    for key in ("number", "expected", "actual"):
        if t[key] is None:
            t["missing"].append(key)
    return t


def rows_of(path):
    """The lines the ticket names, as (net, vat) pairs."""
    with open(path, newline="", encoding="utf-8") as fh:
        return [(float(r["net"]), float(r["vat"])) for r in csv.DictReader(fh)]


def module_of(path):
    """The module at a path, loaded so that its total() can be called."""
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_total(mod, rows):
    """What the code under test returns for these lines."""
    return round(mod.total(rows), 2)


def priced(month_hours, fee, cost):
    """Fixes a month and the margin, by hand and with an agent draft."""
    hand, with_it = HAND, DRAFT + REVIEW
    a, b = month_hours * 60.0 / hand, month_hours * 60.0 / with_it
    return {"minutes": (hand, with_it), "fixes": (a, b),
            "margin": (a * (fee - cost), b * (fee - cost)),
            "problems": [] if REVIEW > 0 and with_it <= hand else
                        ["the draft has no review, or costs more time"]}


def main():
    text = ocr(SCAN)
    t = parse(text)
    print("scan     %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if t["missing"]:
        print("check    FAILED — the ticket did not yield: %s"
              % ", ".join(t["missing"]))
        raise SystemExit(1)
    rows = rows_of(LINES)
    print("ticket   %s — %s" % (t["number"], t["title"]))
    print("         expected %.2f, reported %.2f" % (t["expected"], t["actual"]))
    got = run_total(module_of(BUGGY), rows)
    open_now = abs(got - t["expected"]) > 0.005 and abs(got - t["actual"]) <= 0.005
    print("repro    %d lines from %s: the current code reads %.2f"
          % (len(rows), LINES, got))
    print("check    %s" % ("reproduced — the code returns the ticket's actual "
          "figure, so the fault is confirmed" if open_now
          else "FAILED — the code does not return the ticket's actual figure"))
    fixed = run_total(module_of(PATCH), rows)
    print("patch    %d minutes drafted, %d reviewed; the same test on the patch reads %.2f"
          % (DRAFT, REVIEW, fixed))
    closed = abs(fixed - t["expected"]) <= 0.005
    print("check    %s" % ("fixed — the patch returns the expected figure and "
          "the reproduction is closed" if closed
          else "FAILED — the patch does not return the expected figure"))

    p = priced(MONTH_HOURS, FEE, COST)
    print("money    one fix at a fee of %.2f" % FEE)
    print("  minutes a fix         %d by hand, %d with a draft (%d drafted, %d reviewed)"
          % (HAND, DRAFT + REVIEW, DRAFT, REVIEW))
    print("  fixes a month         %.1f → %.1f at %d sellable hours"
          % (p["fixes"][0], p["fixes"][1], MONTH_HOURS))
    print("  margin a month     {:>9,.2f} → {:>9,.2f}".format(*p["margin"]))
    print("check    price %s" % ("passed — the draft is reviewed and the fix "
          "is no longer than it was" if not p["problems"]
          else "FAILED — " + "; ".join(p["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "ticket": t["number"], "title": t["title"],
        "expected": t["expected"], "actual": t["actual"],
        "reproduced": open_now, "fixed": closed,
        "minutes": list(p["minutes"]), "fixes_a_month": list(p["fixes"]),
        "fee": FEE, "problems": p["problems"],
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if not (open_now and closed) or p["problems"] else 0)


if __name__ == "__main__":
    main()

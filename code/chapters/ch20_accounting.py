"""One supplier invoice, from the scan to the journal and the retainer.

A bookkeeping client sends the month's purchases as scans. This program
runs the OCR engine over an invoice, takes the lines and the totals out of
the text, checks the arithmetic a bookkeeper checks first --- each line is
quantity times unit, the lines add to the net, the VAT is the rate on the
net, the gross is net plus VAT --- posts the double entry, and then prices
the work the way the trade sells it: a monthly retainer, the minutes a
document takes by hand and with an agent draft, and the clients a month
that implies.

    python3 code/chapters/ch20_accounting.py

It needs tesseract on the PATH and the standard library. It writes
examples/accounting/invoice.json.
"""

import datetime
import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/accounting/invoice.png")
OUT = pathlib.Path("examples/accounting/invoice.json")

FEE = 450.00          # the monthly retainer for one client, GBP
MONTH_HOURS = 60      # hours a month the operator can sell
DOCS = 140            # documents in a client's month
HAND, DRAFT, REVIEW = 6, 1, 2   # minutes a document: by hand, drafted, reviewed
COST = 0.002          # what the ledger says one document's draft costs, GBP


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The invoice's lines and totals, or the parts that could not be read."""
    inv = {"items": [], "missing": []}
    head = re.search(r"Invoice\s+(\d+)\D+(\d{1,2} \w+ \d{4})", text)
    if head:
        inv["number"] = head.group(1)
        inv["date"] = datetime.datetime.strptime(
            head.group(2), "%d %B %Y").date()
    else:
        inv["missing"].append("invoice number and date")
    for line in text.splitlines():
        words = line.split()
        if len(words) >= 4 and re.match(r"^\d+\.\d{2}$", words[-1]) \
                and re.match(r"^\d+\.\d{2}$", words[-2]) \
                and re.match(r"^\d+$", words[-3]):
            inv["items"].append((" ".join(words[:-3]), int(words[-3]),
                                 float(words[-2]), float(words[-1])))
    for key, pattern in (("net", r"^NET\s+([\d.]+)"),
                         ("vat", r"^VAT at (\d+) per cent\s+([\d.]+)"),
                         ("total", r"^TOTAL\s+([\d.]+)")):
        m = re.search(pattern, text, re.M)
        if not m:
            inv["missing"].append(key)
        elif key == "vat":
            inv["vat_rate"], inv["vat"] = int(m.group(1)), float(m.group(2))
        else:
            inv[key] = float(m.group(1))
    if not inv["items"]:
        inv["missing"].append("items")
    return inv


def check_invoice(inv):
    """The arithmetic of an invoice, line by line and to the total."""
    problems = []
    for name, qty, unit, amount in inv["items"]:
        if abs(qty * unit - amount) > 0.005:
            problems.append("%s: %d at %.2f is %.2f, not %.2f"
                            % (name, qty, unit, qty * unit, amount))
    lines = sum(i[3] for i in inv["items"])
    if abs(lines - inv["net"]) > 0.005:
        problems.append("the lines add to %.2f, the invoice's net is %.2f"
                        % (lines, inv["net"]))
    if abs(inv["net"] * inv["vat_rate"] / 100.0 - inv["vat"]) > 0.005:
        problems.append("VAT at %d per cent of %.2f is %.2f, not %.2f"
                        % (inv["vat_rate"], inv["net"],
                           inv["net"] * inv["vat_rate"] / 100.0, inv["vat"]))
    if abs(inv["net"] + inv["vat"] - inv["total"]) > 0.005:
        problems.append("net plus VAT is not the total")
    return problems


def journal(inv):
    """The double entry: the cost, the input tax and what is owed."""
    return [("Materials", inv["net"], "Dr"),
            ("VAT control", inv["vat"], "Dr"),
            ("Trade payables", inv["total"], "Cr")]


def priced(docs, month_hours, fee, cost):
    """Clients a month and the margin, by hand and with an agent draft."""
    hand = docs * HAND
    with_it = docs * (DRAFT + REVIEW)
    clients = month_hours * 60.0 / hand, month_hours * 60.0 / with_it
    return {"hand": hand, "with_it": with_it, "drafted": docs * DRAFT,
            "reviewed": docs * REVIEW, "clients": clients,
            "margin": tuple(c * (fee - docs * cost) for c in clients),
            "problems": [] if REVIEW > 0 and with_it <= hand else
                        ["a drafted document has no review, or costs more time"]}


def main():
    text = ocr(SCAN)
    inv = parse(text)
    print("scan     %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if inv["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(inv["missing"]))
        raise SystemExit(1)
    print("invoice  number %s, %s, %d lines"
          % (inv["number"], inv["date"].strftime("%-d %B %Y"), len(inv["items"])))
    print("         net %.2f, VAT at %d per cent %.2f, total %.2f"
          % (inv["net"], inv["vat_rate"], inv["vat"], inv["total"]))
    problems = check_invoice(inv)
    print("check    invoice %s" % ("passed — each line is quantity times unit, "
          "the lines add to the net, the VAT is the rate on the net, and the "
          "gross is net plus VAT" if not problems
          else "FAILED — " + "; ".join(problems)))
    rows = journal(inv)
    dr = sum(r[1] for r in rows if r[2] == "Dr")
    cr = sum(r[1] for r in rows if r[2] == "Cr")
    print("journal  " + " · ".join("%s %s %.2f" % (r[2], r[0], r[1])
                                    for r in rows))
    print("check    journal %s" % ("balanced, %.2f on each side" % dr
                                   if abs(dr - cr) < 0.005 else "FAILED"))

    p = priced(DOCS, MONTH_HOURS, FEE, COST)
    print("retainer one client: %d documents a month, fee %.2f" % (DOCS, FEE))
    print("  minutes a document    %d by hand, %d with a draft (%d drafted, %d reviewed)"
          % (HAND, DRAFT + REVIEW, DRAFT, REVIEW))
    print("  hours a month         %.1f → %.1f" % (p["hand"] / 60.0, p["with_it"] / 60.0))
    print("  clients a month       %.1f → %.1f at %d sellable hours"
          % (p["clients"][0], p["clients"][1], MONTH_HOURS))
    print("  margin a month     {:>9,.2f} → {:>9,.2f}".format(*p["margin"]))
    print("check    retainer %s" % ("passed — every drafted document is "
          "reviewed, and the month is not longer than it was" if not p["problems"]
          else "FAILED — " + "; ".join(p["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "number": inv["number"], "date": str(inv["date"]),
        "items": [list(i) for i in inv["items"]],
        "net": inv["net"], "vat": inv["vat"], "total": inv["total"],
        "journal": [[r[0], r[1], r[2]] for r in rows],
        "retainer": {"fee": FEE, "documents": DOCS,
                     "clients": list(p["clients"]), "margin": list(p["margin"])},
        "problems": problems + p["problems"],
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or p["problems"] or abs(dr - cr) > 0.005 else 0)


if __name__ == "__main__":
    main()

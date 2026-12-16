"""One provenance record, from the scan to the share of the catalogue the firm can defend.

A firm can sell a deliverable whoever made it; what it cannot sell, licence
or defend is a right it cannot name. This program runs the OCR engine over
the record, reads one block per deliverable --- its fee, the human choices
recorded, whether an assignment is signed, how many of the six provenance
fields are present and the warranty it carries --- checks the rule the
chapter states, that an authorship warranty rests on a signed instrument
and six fields, and prices the hole: the fees with no record behind them
and the exclusive premium they cannot carry.

    python3 code/chapters/ch30_rights.py

It needs tesseract on the PATH and the standard library. It writes
examples/rights/authorship.json.
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/rights/authorship.png")
OUT = pathlib.Path("examples/rights/authorship.json")

FIELDS = 6             # the provenance fields one deliverable carries
PREMIUM = 0.25         # the share of the fee an exclusive licence adds


def parse(text):
    """One block per deliverable, the six fields of each, and the total."""
    d = {"items": [], "missing": []}
    cur = None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"DELIVERABLE:\s*(.+)$", line, re.I)
        if m:
            if cur:
                d["items"].append(cur)
            cur = {"deliverable": m.group(1).strip(), "fields": {},
                   "choices": 0, "instrument": "none", "warranty": "none",
                   "fee": 0.0, "fields_held": 0}
            continue
        m = re.match(r"TOTAL:\s*([\d,]+\.\d{2})", line, re.I)
        if m:
            d["total"] = float(m.group(1).replace(",", ""))
            continue
        if cur is None:
            continue
        for label, key in (("FEE", "fee"), ("CHOICES", "choices"),
                           ("INSTRUMENT", "instrument"),
                           ("FIELDS", "fields_held"), ("WARRANTY", "warranty")):
            m = re.match(r"%s:\s*(.+)$" % label, line, re.I)
            if not m:
                continue
            v = m.group(1).strip()
            if key == "fee":
                cur["fee"] = float(v.replace(",", ""))
            elif key in ("choices", "fields_held"):
                cur[key] = int(v) if v.isdigit() else 0
            else:
                cur[key] = v.lower()
    if cur:
        d["items"].append(cur)
    if not d["items"]:
        d["missing"].append("any deliverable on the record")
    if "total" not in d:
        d["missing"].append("the total")
    return d


def complete(item):
    """The resale test: a signed instrument, every field and a human choice."""
    return (item["instrument"] == "signed"
            and item["fields_held"] == FIELDS and item["choices"] >= 1)


def check(d):
    """The fees add to the total, and only a record that passes the resale
    test carries an authorship warranty."""
    problems = []
    s = round(sum(i["fee"] for i in d["items"]), 2)
    if abs(s - d.get("total", 0.0)) > 0.005:
        problems.append("the fees add to %.2f, not the %.2f the record states"
                        % (s, d.get("total", 0.0)))
    for i in d["items"]:
        if i["warranty"] == "authorship" and not complete(i):
            problems.append("%s carries an authorship warranty on %s and %d "
                            "of %d fields" % (i["deliverable"],
                                              i["instrument"],
                                              i["fields_held"], FIELDS))
        if i["fields_held"] > FIELDS:
            problems.append("%s claims %d fields of %d"
                            % (i["deliverable"], i["fields_held"], FIELDS))
    return problems


def money(d):
    """The share of the catalogue with a complete record, the premium it can
    carry and the premium the hole cannot."""
    whole = d.get("total", 0.0)
    good = [i for i in d["items"] if complete(i)]
    bad = [i for i in d["items"] if not complete(i)]
    charged = sum(i["fee"] for i in good) * PREMIUM
    foregone = sum(i["fee"] for i in bad) * PREMIUM
    return {
        "complete": good, "holes": bad,
        "fee_complete": sum(i["fee"] for i in good),
        "fee_holes": sum(i["fee"] for i in bad),
        "share": (len(good) / len(d["items"])) if d["items"] else 0.0,
        "charged": charged, "foregone": foregone,
        "whole_premium": whole * PREMIUM,
        "losing": max(bad, key=lambda i: i["fee"]) if bad else None,
    }


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the record, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("record   %d deliverables, fees total {:,.2f}"
          .format(d["total"]) % len(d["items"]))
    problems = check(d)
    print("check    record %s" % (
        "passed — the fees add to the total, and only a signed record with "
        "six fields carries the authorship warranty" if not problems
        else "FAILED — " + "; ".join(problems)))

    m = money(d)
    print("money    {} of {} deliverables carry a complete record: {:,.2f} of "
          "{:,.2f}".format(len(m["complete"]), len(d["items"]),
                           m["fee_complete"], d["total"]))
    print("  the premium       at {:.0f} per cent, {:,.2f} chargeable and "
          "{:,.2f} the hole cannot carry".format(PREMIUM * 100,
                                                 m["charged"],
                                                 m["foregone"]))
    if m["losing"]:
        print("  the largest hole  {}: {:,.2f}, no instrument, {} of {} fields"
              .format(m["losing"]["deliverable"], m["losing"]["fee"],
                      m["losing"]["fields_held"], FIELDS))
    money_problems = []
    if abs(m["charged"] + m["foregone"] - m["whole_premium"]) > 0.005:
        money_problems.append("the premium on the whole is not the two parts")
    if not m["complete"]:
        money_problems.append("no deliverable passes the resale test")
    print("check    money %s" % (
        "passed — the premium chargeable and the premium foregone add to "
        "{:,.2f} on the month".format(m["whole_premium"])
        if not money_problems else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN),
        "items": d["items"], "total": d["total"],
        "complete": [i["deliverable"] for i in m["complete"]],
        "holes": [i["deliverable"] for i in m["holes"]],
        "fee_complete": m["fee_complete"], "fee_holes": m["fee_holes"],
        "premium_chargeable": m["charged"], "premium_foregone": m["foregone"],
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()

"""One check register, from the scan to the cost of the check and what it leaves uncovered.

When an agent's answer costs a client money the party the law makes answer
is the firm, and the firm answers through a named person. This program
runs the OCR engine over the month's check register, reads one block per
deliverable type --- the items delivered, the person who checked them, the
dated standard and the minutes --- checks the register against the month's
hours, and prices the check: the hours, the cost at the operator's rate,
the cost of an item and the exposure the check stands in front of.

    python3 code/chapters/ch31_liability.py

It needs tesseract on the PATH and the standard library. It writes
examples/liability/checks.json.
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/liability/checks.png")
OUT = pathlib.Path("examples/liability/checks.json")

RATE = 45.00           # the operator's hour, GBP
ORDER = 812.02         # what one wrong answer cost in the case the chapter cites
CEILING = 0.25         # the most of the month the check may take


def parse(text):
    """One block per deliverable type, the total and the month's hours."""
    d = {"types": [], "missing": []}
    m = re.search(r"TOTAL ITEMS:\s*(\d+)", text, re.I)
    d["total"] = int(m.group(1)) if m else None
    if d["total"] is None:
        d["missing"].append("the total items")
    m = re.search(r"MONTH HOURS:\s*([\d.]+)", text, re.I)
    d["month_hours"] = float(m.group(1)) if m else None
    if d["month_hours"] is None:
        d["missing"].append("the month's hours")
    cur = None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"TYPE:\s*(.+)$", line, re.I)
        if m:
            if cur:
                d["types"].append(cur)
            cur = {"type": m.group(1).strip(), "items": 0, "checker": "",
                   "standard": "", "minutes": 0}
            continue
        if cur is None:
            continue
        for label, key in (("ITEMS", "items"), ("CHECKER", "checker"),
                           ("STANDARD", "standard"), ("MINUTES", "minutes")):
            m = re.match(r"%s:\s*(.+)$" % label, line, re.I)
            if not m:
                continue
            v = m.group(1).strip()
            cur[key] = int(v) if key in ("items", "minutes") and v.isdigit() else v
    if cur:
        d["types"].append(cur)
    if not d["types"]:
        d["missing"].append("any deliverable type")
    return d


def a_person(name):
    """A checker is a person: not the agent, the model or the provider."""
    low = name.lower()
    return bool(name) and not any(w in low for w in
                                  ("agent", "model", "assistant", "provider"))


def check_minutes(d):
    """The minutes the check takes: each type's minutes for each of its items."""
    return sum(t["items"] * t["minutes"] for t in d["types"])


def check(d):
    """The register the chapter asks for: the items add to the total, every
    type names a person and a dated standard, and the check fits the month."""
    problems = []
    s = sum(t["items"] for t in d["types"])
    if d["total"] is not None and s != d["total"]:
        problems.append("the types add to %d items, not the %d the register "
                        "states" % (s, d["total"]))
    for t in d["types"]:
        if not a_person(t["checker"]):
            problems.append("%s has no person on the check" % t["type"])
        if not re.match(r"dated\s+\d", t["standard"], re.I):
            problems.append("%s has no dated standard" % t["type"])
        if t["minutes"] <= 0:
            problems.append("%s is checked in no minutes" % t["type"])
    minutes = check_minutes(d)
    if d["month_hours"] and minutes > d["month_hours"] * 60:
        problems.append("the check takes %.1f hours of a %.0f-hour month"
                        % (minutes / 60, d["month_hours"]))
    return problems


def money(d):
    """The check as hours, as money, as a share of the month and against
    what one wrong answer costs."""
    minutes = check_minutes(d)
    items = sum(t["items"] for t in d["types"])
    hours = minutes / 60.0
    cost = hours * RATE
    uncovered = sum(t["items"] for t in d["types"] if not a_person(t["checker"]))
    return {
        "minutes": minutes, "items": items, "hours": hours, "cost": cost,
        "per_item": cost / items if items else 0.0,
        "share": hours / d["month_hours"] if d["month_hours"] else 0.0,
        "uncovered": uncovered,
        "exposure": items * ORDER,
        "multiple": (items * ORDER) / cost if cost else 0.0,
    }


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the register, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    minutes = check_minutes(d)
    print("register %d types, %d items, %d minutes of check against a %.0f-hour month"
          % (len(d["types"]), sum(t["items"] for t in d["types"]), minutes,
             d["month_hours"]))
    problems = check(d)
    print("check    register %s" % (
        "passed — the items add to the total, every type names a person on "
        "the check and a dated standard, and the check fits the month"
        if not problems else "FAILED — " + "; ".join(problems)))

    m = money(d)
    print("money    {:.1f} hours of check at {:,.2f}: {:,.2f} a month, {:,.2f} an item"
          .format(m["hours"], RATE, m["cost"], m["per_item"]))
    print("  the month         {:.1f} of {:.0f} hours: {:.0f} per cent"
          .format(m["hours"], d["month_hours"], 100 * m["share"]))
    print("  with no name      {} of {} items".format(m["uncovered"],
                                                       m["items"]))
    print("  the exposure      {} items at {:,.2f} an order: {:,.2f}, {:.1f} times "
          "the check".format(m["items"], ORDER, m["exposure"], m["multiple"]))
    money_problems = []
    if m["share"] > CEILING:
        money_problems.append("the check takes %.0f per cent of the month, "
                              "above the %.0f per cent ceiling"
                              % (100 * m["share"], 100 * CEILING))
    if m["uncovered"]:
        money_problems.append("%d items carry no person on the check"
                              % m["uncovered"])
    print("check    money %s" % (
        "passed — the check is a person on every item and costs {:.0f} per "
        "cent of the month".format(100 * m["share"])
        if not money_problems else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN), "types": d["types"], "total_items": d["total"],
        "month_hours": d["month_hours"], "minutes": m["minutes"],
        "hours": m["hours"], "cost": m["cost"], "per_item": m["per_item"],
        "share": m["share"], "uncovered": m["uncovered"],
        "exposure": m["exposure"],
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()

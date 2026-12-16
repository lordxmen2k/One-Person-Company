"""One deployer statement, from the scan to the page's price and the order it answers.

A firm that puts an agent to work on a client's matter is a deployer, and
the law's instrument is a record rather than a capability. This program
runs the OCR engine over the statement, reads one block per system --- its
provider, purpose, the data that enters, the check on the way out, the
destination, whether the output is published, its disclosure and its place
against the annex list --- reads the marketing claims and the run beside
each, checks the page is complete, and prices it against the order the
regulator made for a claim no run could support.

    python3 code/chapters/ch34_deployer.py

It needs tesseract on the PATH and the standard library. It writes
examples/deployer/statement.json.
"""

import datetime
import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/deployer/statement.png")
OUT = pathlib.Path("examples/deployer/statement.json")

RATE = 45.00            # the operator's hour, GBP
PAGE_HOURS = 1.5        # hours the page takes, a year, twice
PAGE_READS = 2          # the page is read twice a year
ORDER = 193000.00       # the order against a claim no run supported
ANNEX_III = datetime.date(2027, 12, 2)   # the high-risk chapter's date


def parse(text):
    """One block per system, one per claim, and the legal name."""
    d = {"systems": [], "claims": [], "missing": []}
    m = re.search(r"LEGAL NAME:\s*(.+)$", text, re.I | re.M)
    if m:
        d["name"] = m.group(1).strip()
    else:
        d["missing"].append("the legal name")
    cur, kind = None, None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"(SYSTEM|CLAIM):\s*(.+)$", line, re.I)
        if m:
            if cur:
                bucket = "claims" if kind == "claim" else "systems"
                d[bucket].append(cur)
            kind = m.group(1).lower()
            cur = {"name": m.group(2).strip()}
            if kind == "claim":
                cur["run"] = None
            continue
        if cur is None:
            continue
        m = re.match(r"([A-Z ]+):\s*(.*)$", line)
        if not m:
            continue
        label, value = m.group(1).strip().lower(), m.group(2).strip()
        if kind == "claim":
            if label == "run":
                cur["run"] = None if value.lower() == "none" else value
        else:
            cur[label.replace(" ", "_")] = value
    if cur:
        d["claims" if kind == "claim" else "systems"].append(cur)
    if not d["systems"]:
        d["missing"].append("any system")
    if not d["claims"]:
        d["missing"].append("any claim")
    return d


FIELDS = ("provider", "purpose", "data", "check", "published", "list")


def check(d):
    """Every system has its seven fields, the check is a person, and a
    published output carries its disclosure."""
    problems = []
    for s in d["systems"]:
        for k in FIELDS:
            if not s.get(k):
                problems.append("%s has no %s" % (s["name"], k))
        low = s.get("check", "").lower()
        if any(w in low for w in ("agent", "model", "itself")):
            problems.append("%s is checked by no person" % s["name"])
        if s.get("published", "").lower().startswith("yes") \
                and "disclos" not in s.get("published", "").lower():
            problems.append("%s is published with no disclosure" % s["name"])
        if s.get("list", "").lower() not in ("outside", "on the list"):
            problems.append("%s has no annex decision" % s["name"])
    return problems


def money(d):
    """The systems and the list, the claims and their runs, the page's cost
    and the order it answers."""
    systems = d["systems"]
    listed = [s for s in systems if s.get("list", "").lower() == "on the list"]
    claims = d["claims"]
    supported = [c for c in claims if c.get("run")]
    cost = PAGE_HOURS * PAGE_READS * RATE
    return {
        "systems": len(systems), "listed": listed,
        "outside": len(systems) - len(listed),
        "claims": len(claims), "supported": len(supported),
        "delete": [c["name"] for c in claims if not c.get("run")],
        "cost": cost, "multiple": ORDER / cost if cost else 0.0,
        "coverage": (len(supported) / len(claims)) if claims else 0.0,
    }


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the statement, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("page     {}, {} systems, {} claims".format(
        d["name"], len(d["systems"]), len(d["claims"])))
    problems = check(d)
    print("check    page %s" % (
        "passed — every system names its provider, purpose, data, check and "
        "publication, the check is a person and every annex decision is "
        "written; every published output carries its disclosure"
        if not problems else "FAILED — " + "; ".join(problems)))

    m = money(d)
    print("money    {} systems: {} outside the annex list and {} on it, due {}"
          .format(m["systems"], m["outside"], len(m["listed"]),
                  ANNEX_III.strftime("%-d %B %Y")))
    print("  the claims        {} written, {} with a run: {:.0f} per cent "
          "substantiated".format(m["claims"], m["supported"],
                                 100 * m["coverage"]))
    if m["delete"]:
        print("  to delete         {}".format("; ".join(m["delete"])))
    print("  the page          {:.1f} hours at {:,.2f}, read {} times a year: "
          "{:,.2f}".format(PAGE_HOURS, RATE, PAGE_READS, m["cost"]))
    print("  the order         {:,.2f} for a claim no run supports: {:,.1f} times "
          "the page".format(ORDER, m["multiple"]))
    money_problems = []
    if not m["supported"]:
        money_problems.append("not one claim has a run behind it")
    for s in m["listed"]:
        if ANNEX_III <= datetime.date(2027, 3, 1):
            money_problems.append("%s is on the list and the chapter applies"
                                  % s["name"])
    print("check    money %s" % (
        "passed — {} of {} claims rest on a run and the page costs {:,.2f} a "
        "year against a {:,.2f} order".format(m["supported"], m["claims"],
                                               m["cost"], ORDER)
        if not money_problems else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN), "legal_name": d["name"],
        "systems": d["systems"], "claims": d["claims"],
        "on_list": [s["name"] for s in m["listed"]],
        "outside": m["outside"], "claims_supported": m["supported"],
        "claims_to_delete": m["delete"], "page_cost": m["cost"],
        "order": ORDER, "multiple": m["multiple"],
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()

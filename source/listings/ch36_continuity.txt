"""One rehearsal record, from the scan to the two weeks the firm has to survive.

The firm has one person, so the record has to run for two weeks without that
person, and a rehearsal is the only test of it. This program runs the OCR
engine over the rehearsal record, reads the runner, the days, the unresolved
items, the vault and the two open-invoice figures, reads one block per
credential --- who else administers it and how long the revocation took ---
checks the record against the rules the chapter states, and prices the
exposure: the revenue of the days, the invoices open and the cost of the
rehearsal that stands in front of them.

    python3 code/chapters/ch36_continuity.py

It needs tesseract on the PATH and the standard library. It writes
examples/continuity/rehearsal.json.
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/continuity/rehearsal.png")
OUT = pathlib.Path("examples/continuity/rehearsal.json")

WORKING_DAYS = 22       # working days in a month
HOURS = 8.0             # the operator's hours in a working day
RATE = 45.00            # the operator's hour, GBP
REVOKE_LIMIT = 30       # minutes a revocation may take
MAX_UNRESOLVED = 3      # items the runner could not resolve alone


def parse(text):
    """The runner, the days, the two invoice figures and one block per credential."""
    d = {"credentials": [], "missing": []}
    m = re.search(r"RUNNER:\s*(.+)$", text, re.I | re.M)
    if m:
        d["runner"] = m.group(1).strip()
    else:
        d["missing"].append("the runner")
    for label, key, cast in (("DAYS", "days", int),
                             ("UNRESOLVED", "unresolved", int),
                             ("INCOME A MONTH", "income", float),
                             ("LEDGER OPEN INVOICES", "ledger", float),
                             ("SHEET OPEN INVOICES", "sheet", float)):
        m = re.search(r"%s:\s*([\d,]+(?:\.\d{2})?)" % label, text, re.I)
        if m:
            d[key] = cast(m.group(1).replace(",", ""))
        else:
            d["missing"].append(label.lower())
    d["vault"] = bool(re.search(r"VAULT:\s*opened by\s+(.+)$", text,
                                re.I | re.M))
    cur = None
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"CREDENTIAL:\s*(.+)$", line, re.I)
        if m:
            if cur:
                d["credentials"].append(cur)
            cur = {"credential": m.group(1).strip(), "admin": "", "minutes": None}
            continue
        if cur is None:
            continue
        m = re.match(r"ADMIN:\s*(.+)$", line, re.I)
        if m:
            cur["admin"] = m.group(1).strip()
        m = re.match(r"REVOKED:\s*(\d+)\s*minutes?", line, re.I)
        if m:
            cur["minutes"] = int(m.group(1))
    if cur:
        d["credentials"].append(cur)
    if not d["credentials"]:
        d["missing"].append("any credential")
    return d


def check(d):
    """The vault was opened, the sheet agrees with the ledger, every credential
    has an administrator who is not the owner and was revoked in minutes."""
    problems = []
    if not d["vault"]:
        problems.append("no vault was opened through the emergency path")
    if abs(d["ledger"] - d["sheet"]) > 0.005:
        problems.append("the sheet states %.2f open, the ledger %.2f"
                        % (d["sheet"], d["ledger"]))
    for c in d["credentials"]:
        low = c["admin"].lower()
        if not low or low.startswith(("the owner", "owner")) or low == "none":
            problems.append("%s is administered by the owner only" % c["credential"])
        if c["minutes"] is None:
            problems.append("%s was not revoked in the rehearsal" % c["credential"])
        elif c["minutes"] > REVOKE_LIMIT:
            problems.append("%s took %d minutes to revoke" % (c["credential"],
                                                              c["minutes"]))
    if d["unresolved"] > MAX_UNRESOLVED:
        problems.append("%d items the runner could not resolve" % d["unresolved"])
    return problems


def money(d):
    """The days' revenue, the open invoices, the cost of the rehearsal and the
    slowest revocation."""
    day = d["income"] / WORKING_DAYS if d["income"] else 0.0
    days = day * d["days"]
    cost = d["days"] * HOURS * RATE
    revoked = [c["minutes"] for c in d["credentials"] if c["minutes"] is not None]
    return {
        "day": day, "days": days, "open": d["ledger"], "cost": cost,
        "multiple": (d["ledger"] / cost) if cost else 0.0,
        "exposed": days + d["ledger"], "slowest": max(revoked) if revoked else 0,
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
    print("record   {} ran {} working days: {} credentials, {} items unresolved"
          .format(d["runner"], d["days"], len(d["credentials"]),
                  d["unresolved"]))
    problems = check(d)
    print("check    record %s" % (
        "passed — the vault was opened, every credential has an administrator "
        "who is not the owner and was revoked in minutes, and the sheet "
        "agrees with the ledger" if not problems
        else "FAILED — " + "; ".join(problems)))

    m = money(d)
    print("money    {} working days of a {:,.2f} month: {:,.2f}, and {:,.2f} "
          "of open invoices".format(d["days"], d["income"], m["days"],
                                    m["open"]))
    print("  the rehearsal     {} days at {:,.2f} over {:.1f} hours: {:,.2f}"
          .format(d["days"], RATE, HOURS, m["cost"]))
    print("  the exposure      {:,.2f} open while the owner is unreachable: "
          "{:.1f} times the rehearsal".format(m["open"], m["multiple"]))
    print("  revocation        the slowest credential, {} minutes; {} of {} "
          "in minutes".format(m["slowest"], len(d["credentials"]),
                              len(d["credentials"])))
    money_problems = []
    if m["multiple"] <= 1:
        money_problems.append("the rehearsal costs more than the invoices it "
                              "stands in front of")
    if m["slowest"] > REVOKE_LIMIT:
        money_problems.append("a revocation took %d minutes" % m["slowest"])
    print("check    money %s" % (
        "passed — every credential was revoked in under {} minutes and the "
        "rehearsal costs {:,.2f} against {:,.2f} open".format(
            REVOKE_LIMIT, m["cost"], m["open"])
        if not money_problems else "FAILED — " + "; ".join(money_problems)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN), "runner": d["runner"], "days": d["days"],
        "unresolved": d["unresolved"], "credentials": d["credentials"],
        "income": d["income"], "open_invoices": d["ledger"],
        "day": m["day"], "days_revenue": m["days"], "rehearsal_cost": m["cost"],
        "multiple": m["multiple"], "slowest_revocation": m["slowest"],
        "problems": problems + money_problems,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money_problems else 0)


if __name__ == "__main__":
    main()

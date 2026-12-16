"""One prospect list, from the scan to the calls a month of finding work buys.

Work comes from a list, and the list is fit or it is waste. This program
runs the OCR engine over the prospect list, reads each firm's sector,
staff, budget and fit, keeps the firms a firm of one can serve --- the
staff band and the budget floor written in the constants --- and works
the month: the calls it takes to win a client, the hours those calls and
the job's delivery take, the jobs those hours buy and what the fee comes
to an hour once the finding is paid for.

    python3 code/chapters/ch08_finding.py
"""

import json
import pathlib

from kit import ocr

SCAN = pathlib.Path("examples/finding/prospects.png")
OUT = pathlib.Path("examples/finding/prospects.json")

STAFF = (10, 60)       # the staff band a firm of one can serve
BUDGET = 800.00        # the least budget a job is worth quoting
FEE = 900.00           # the fee of one job, GBP
CONTACTS = 8           # contacts to win one client
MINUTES = 30           # minutes a contact
DELIVERY = 6.0         # hours to deliver and review one job
MONTH_HOURS = 30.0     # hours a month the operator gives to the work
RATE = 45.00           # the least a working hour is worth, GBP


def parse(text):
    """The list's rows, read from the right so a firm's name may hold spaces."""
    d = {"rows": [], "missing": []}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.upper().startswith(("PROSPECT LIST", "FIRM")):
            continue
        cells = ([c.strip() for c in line.split("|") if c.strip()]
                 if "|" in line else line.split())
        try:
            fit, budget = cells[-1], float(cells[-2].replace(",", ""))
            staff, sector = int(cells[-3]), cells[-4]
        except (ValueError, IndexError):
            if len(cells) > 2:
                d["missing"].append(line[:24])
            continue
        firm = " ".join(cells[:-4])
        if not firm:
            d["missing"].append(line[:24])
            continue
        d["rows"].append({"firm": firm, "sector": sector, "staff": staff,
                          "budget": budget, "fit": fit})
    if not d["rows"]:
        d["missing"].append("any row of the list")
    return d


def in_band(row):
    """Whether a firm is one this operator can serve."""
    return STAFF[0] <= row["staff"] <= STAFF[1] and row["budget"] >= BUDGET


def check(d):
    """Every row has a sector, a staff count, a budget and a fit, and the band holds firms."""
    problems = list(d["missing"])
    for row in d["rows"]:
        if not row["sector"] or row["fit"] not in ("warm", "cold"):
            problems.append("%s has no sector or no fit word" % row["firm"])
    if not any(in_band(r) for r in d["rows"]):
        problems.append("no firm on the list is in the band")
    return problems


def money(month_hours, contacts, minutes, delivery, fee, rate):
    """Jobs a month once the finding is paid for, and what the fee comes to an hour."""
    finding = contacts * minutes / 60.0
    per_job = finding + delivery
    jobs = month_hours / per_job if per_job else 0.0
    revenue = jobs * fee
    hour = revenue / month_hours if month_hours else 0.0
    problems = []
    if jobs < 1.0:
        problems.append("a job a month does not fit in the %.0f hours" % month_hours)
    if hour < rate:
        problems.append("an hour of the month comes to %.2f, under the %.2f floor" % (hour, rate))
    return {"finding": finding, "per_job": per_job, "jobs": jobs, "revenue": revenue,
            "hour": hour, "finding_hours": jobs * finding, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → %d rows of firms, tesseract" % (SCAN, len(d["rows"])))
    problems = check(d)
    band = [r for r in d["rows"] if in_band(r)]
    print("band      %d of %d in the band (staff %d to %d, budget %.0f or more)"
          % (len(band), len(d["rows"]), STAFF[0], STAFF[1], BUDGET))
    for r in band:
        print("            %-18s %-9s %3d staff   %7.0f" % (r["firm"], r["sector"], r["staff"], r["budget"]))
    print("check     list %s" % ("passed — every row has a sector, a staff count, a budget "
          "and a fit word, and the band holds firms" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(MONTH_HOURS, CONTACTS, MINUTES, DELIVERY, FEE, RATE)
    print("outreach  %d contacts to win one at %d minutes a contact: %.1f hours, "
          "and the band holds %d of them" % (CONTACTS, MINUTES, m["finding"], len(band)))
    print("month     %.1f hours, a job takes %.1f hours (%.1f finding, %.1f delivering): %.1f jobs"
          % (MONTH_HOURS, m["per_job"], m["finding"], DELIVERY, m["jobs"]))
    print("  finding hours     %.1f of the %.1f" % (m["finding_hours"], MONTH_HOURS))
    print("  revenue a month   {:>9,.2f} at {:,.2f} a job".format(m["revenue"], FEE))
    print("  per hour         %8.2f across the month, floor %.2f" % (m["hour"], RATE))
    print("check     price %s" % ("passed — the fee pays for finding the work as well as delivering it"
          if not m["problems"] else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "rows": d["rows"], "band": band,
                               "jobs_a_month": m["jobs"], "revenue_a_month": m["revenue"],
                               "per_hour": m["hour"], "problems": problems + m["problems"]},
                              indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

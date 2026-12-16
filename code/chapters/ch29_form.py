"""One page of company forms, from the scan to the form the cash can pay.

Deciding the form is not a comparison of fees. It is the obligation the
operator expects to exceed the cash the firm holds. This program runs the
OCR engine over the page, reads the cash, the obligation and the monthly
set-aside, reads each form's capital, its one-off filing fee and its annual
cost, checks the page against the rule the chapter states --- a form whose
capital cannot be paid is not a choice --- and prices the separation: the
exposure, the first year, five years, and the multiple the form costs
against the obligation it moves off the owner's name.

    python3 code/chapters/ch29_form.py

It needs tesseract on the PATH and the standard library. It writes
examples/form/fees.json.
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/form/fees.png")
OUT = pathlib.Path("examples/form/fees.json")

YEARS = 5              # the years the form is costed over
MONTHS = 12            # the months the set-aside is collected over


def parse(text):
    """The cash, the obligation, the set-aside and one row per form."""
    d = {"forms": [], "missing": []}
    m = re.search(r"CASH:\s*([\d,]+\.\d{2})", text, re.I)
    if m:
        d["cash"] = float(m.group(1).replace(",", ""))
    else:
        d["missing"].append("the cash")
    m = re.search(r"OBLIGATION:\s*([\d,]+\.\d{2}),\s*(.+)", text, re.I)
    if m:
        d["obligation"] = float(m.group(1).replace(",", ""))
        d["what"] = m.group(2).strip()
    else:
        d["missing"].append("the obligation")
    m = re.search(r"SET ASIDE:\s*([\d,]+\.\d{2})\s*a month", text, re.I)
    if m:
        d["set_aside"] = float(m.group(1).replace(",", ""))
    else:
        d["missing"].append("the set-aside")
    started = False
    for line in text.splitlines():
        line = line.strip()
        if line.upper().startswith("FORM"):
            started = True
            continue
        if not started or not line:
            continue
        cells = [c.strip() for c in line.split("|") if c.strip()] \
            if "|" in line else line.split()
        if len(cells) < 4:
            continue
        try:
            capital, filing, annual = (float(c.replace(",", ""))
                                       for c in cells[-3:])
        except ValueError:
            continue
        d["forms"].append((" ".join(cells[:-3]), capital, filing, annual))
    if not d["forms"]:
        d["missing"].append("any form on the page")
    return d


def priced(d, years=YEARS, months=MONTHS):
    """What each form costs the cash, one year in and over the years, and
    whether the cash and the set-aside can pay for it."""
    out = []
    for name, capital, filing, annual in d["forms"]:
        out.append({
            "form": name, "capital": capital, "filing": filing,
            "annual": annual,
            "year_one": filing + annual,
            "over_years": filing + years * annual,
            "payable": capital <= d["cash"]
                       and annual <= d["set_aside"] * months,
        })
    choices = [f for f in out if f["payable"]]
    charged = [f for f in choices if f["over_years"] > 0]
    cheapest = min(charged, key=lambda f: f["over_years"]) if charged else None
    exposure = d["obligation"] - d["cash"]
    return {
        "forms": out,
        "choices": choices,
        "cheapest": cheapest,
        "exposure": exposure,
        "multiple": (exposure / cheapest["over_years"]
                     if cheapest and cheapest["over_years"] else 0.0),
        "locked": max(choices, key=lambda f: f["capital"]) if choices else None,
    }


def check(d):
    """The rule the page is read for: the obligation is larger than the
    cash, every form is priced, and the cash and the set-aside pay for at
    least one of them."""
    problems = []
    if d["obligation"] <= d["cash"]:
        problems.append("the obligation does not exceed the cash: the form "
                        "is a fee and a file, not a separation")
    for name, capital, filing, annual in d["forms"]:
        if min(capital, filing, annual) < 0:
            problems.append("%s carries a negative cost" % name)
    priced_forms = [f for f in priced(d)["forms"] if f["payable"]]
    if not priced_forms:
        problems.append("no form can be paid from the cash and the set-aside")
    return problems


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan     %s → %d lines of the page, tesseract"
          % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check    FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    print("page     cash {:,.2f}; obligation {:,.2f}, {}; {:,.2f} set aside a month"
          .format(d["cash"], d["obligation"], d["what"], d["set_aside"]))
    problems = check(d)
    print("check    page %s" % (
        "passed — the obligation exceeds the cash and every form is priced"
        if not problems else "FAILED — " + "; ".join(problems)))

    m = priced(d)
    print("money    exposure {:,.2f} above the cash at {:,.2f}"
          .format(m["exposure"], d["cash"]))
    print("  %-18s %9s %10s %11s" % ("form", "capital", "year one",
                                      "five years"))
    for f in m["forms"]:
        print("  {:<18s} {:>9,.2f} {:>10,.2f} {:>11,.2f}  {}".format(
            f["form"], f["capital"], f["year_one"], f["over_years"],
            "choice" if f["payable"] else "the capital is more than the cash"))
    c = m["cheapest"]
    print("  cheapest           {}: {:,.2f} over {} years against {:,.2f} of "
          "exposure, {:.1f} times".format(c["form"], c["over_years"], YEARS,
                                          m["exposure"], m["multiple"]))
    lock = m["locked"]
    print("  capital locked     {} {:,.2f}, {:.0f} per cent of the cash"
          .format(lock["form"], lock["capital"],
                  100 * lock["capital"] / d["cash"]))
    money = []
    if not m["choices"]:
        money.append("no form the cash can pay")
    if not m["cheapest"]:
        money.append("no form the cash pays carries a filing fee")
    if m["exposure"] <= 0:
        money.append("nothing is at arm's length")
    print("check    money %s" % (
        "passed — the cheapest form the cash pays costs {:,.2f} over {} years "
        "against {:,.2f} at arm's length".format(c["over_years"], YEARS,
                                                 m["exposure"])
        if not money else "FAILED — " + "; ".join(money)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "document": str(SCAN),
        "cash": d["cash"], "obligation": d["obligation"],
        "what": d["what"], "set_aside": d["set_aside"],
        "forms": m["forms"], "exposure": m["exposure"],
        "cheapest": m["cheapest"]["form"], "multiple": m["multiple"],
        "capital_locked": m["locked"]["capital"],
        "problems": problems + money,
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote    %s" % OUT)
    raise SystemExit(1 if problems or money else 0)


if __name__ == "__main__":
    main()

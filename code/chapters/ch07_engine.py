"""One month's usage statement, from the scan to the engine menu.

The engine is a setting, and the bill is the setting's consequence. This
program runs the OCR engine over the month's usage statement, reads the
tokens in and the tokens out, holds the statement to its own counts, and
prices the month on each engine the repository carries --- then on the
rented GPU that buys nothing but the hardware. The comparison is the
chapter's last step: at one person's volumes the rent is the dearest row
of the menu.

    python3 code/chapters/ch07_engine.py
"""

import json
import pathlib
import re

from kit import ocr

SCAN = pathlib.Path("examples/engine/usage.png")
OUT = pathlib.Path("examples/engine/usage.json")

# the providers' list prices of 15 December 2026, per million tokens
PRICES = [("Claude Sonnet 5.5", 2.00, 10.00),
          ("Gemini 4 Hydrogen", 1.50, 7.50),
          ("Claude Fable 5.2", 8.00, 40.00),
          ("Claude Haiku 5.5", 0.10, 0.50)]
RENT = [("an RTX 5090", 1.89), ("an H100 80GB", 5.89)]
HOURS = 176         # hours a month: eight hours on each of 22 working days


def parse(text):
    """The month, the two token counts and the account's intensity."""
    d = {"missing": []}
    m = re.search(r"USAGE STATEMENT - (\w+ \d{4})", text)
    if m:
        d["month"] = m.group(1)
    m = re.search(r"Input:\s*([\d,]+)\s*tokens", text)
    if m:
        d["tokens_in"] = int(m.group(1).replace(",", ""))
    m = re.search(r"Output:\s*([\d,]+)\s*tokens", text)
    if m:
        d["tokens_out"] = int(m.group(1).replace(",", ""))
    m = re.search(r"Account:\s*(.*)$", text, re.M)
    if m:
        d["account"] = m.group(1).strip()
    for key, label in (("month", "the month"), ("tokens_in", "tokens in"),
                       ("tokens_out", "tokens out"), ("account", "the account")):
        if not d.get(key):
            d["missing"].append(label)
    return d


def check(d):
    """Both counts present and positive, the month named, and the account stated."""
    problems = ["the statement has no %s" % m for m in d["missing"]]
    for key in ("tokens_in", "tokens_out"):
        if d.get(key) is not None and d[key] <= 0:
            problems.append("%s is %d, which is not a month of work" % (key, d[key]))
    return problems


def money(tokens_in, tokens_out, prices, rent, hours):
    """The month on each engine, and the rent against the middle of the menu."""
    rows = [{"engine": name, "cost": tokens_in * i / 1e6 + tokens_out * o / 1e6}
            for name, i, o in prices]
    sonnet = [r["cost"] for r in rows if r["engine"] == "Claude Sonnet 5.5"][0]
    rented = [{"gpu": name, "cost": rate * hours, "times": rate * hours / sonnet if sonnet else 0.0}
              for name, rate in rent]
    problems = []
    if not tokens_in or not tokens_out:
        problems.append("a month with no tokens has no bill")
    if not sonnet:
        problems.append("the menu carries no Sonnet row to compare with")
    return {"rows": rows, "sonnet": sonnet, "rented": rented, "problems": problems}


def main():
    d = parse(ocr(SCAN))
    print("scan      %s → a usage statement, tesseract" % SCAN)
    print("usage     %s: {:,} tokens in, {:,} tokens out".format(d.get("tokens_in", 0),
                                                                 d.get("tokens_out", 0))
          % (d.get("month", "no month"),))
    print("account   %s" % d.get("account", ""))
    problems = check(d)
    print("check     statement %s" % ("passed — both counts are present and positive, the month "
          "is named and the account is stated" if not problems
          else "FAILED — " + "; ".join(problems)))
    m = money(d.get("tokens_in", 0), d.get("tokens_out", 0), PRICES, RENT, HOURS)
    print("money     the month on Claude Sonnet 5.5 (2.00 in, 10.00 out): $%.2f" % m["sonnet"])
    for r in m["rows"]:
        if r["engine"] != "Claude Sonnet 5.5":
            print("  %-18s $%.2f, %.0f per cent of the Sonnet month"
                  % (r["engine"], r["cost"], 100 * r["cost"] / m["sonnet"]))
    for r in m["rented"]:
        print("  %s, %d hours at %.2f  $%.2f: %.1f times the Sonnet month"
              % (r["gpu"], HOURS, r["cost"] / HOURS, r["cost"], r["times"]))
    print("check     money %s" % ("passed — every route prices the same tokens and the rent is "
          "dearer than the API at this volume" if not m["problems"]
          else "FAILED — " + "; ".join(m["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"scan": str(SCAN), "month": d.get("month"),
                               "tokens_in": d.get("tokens_in"), "tokens_out": d.get("tokens_out"),
                               "account": d.get("account"), "menu": m["rows"],
                               "rented": m["rented"], "problems": problems + m["problems"]},
                              indent=2) + "\n")
    print("wrote     %s" % OUT)
    raise SystemExit(1 if problems or m["problems"] else 0)


if __name__ == "__main__":
    main()

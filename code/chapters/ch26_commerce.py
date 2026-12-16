"""One customer order, from the scan to the margin.

A shop receives orders as emails printed to paper and scanned, against a
supplier price list it also has as a scan. This program runs the OCR
engine over both, takes the item, cost, retail price and stock of each
line, takes the quantities ordered, checks that every item ordered is on
the list, that the stock covers it and that the retail price is above the
cost, and prices the shop's month: orders a month, minutes an order by
hand and with a draft, the margin and the hours it takes to earn it.

    python3 code/chapters/ch26_commerce.py

It needs tesseract on the PATH and the standard library. It writes
examples/commerce/order.json.
"""

import json
import pathlib
import re
import subprocess

SCAN = pathlib.Path("examples/commerce/order.png")
OUT = pathlib.Path("examples/commerce/order.json")

ORDERS_DAY = 12       # orders a day through the shop
HAND, DRAFT, REVIEW = 9, 2, 3    # minutes an order: by hand, drafted, reviewed
COST = 0.01           # what the ledger says one order's draft costs, GBP


def ocr(scan):
    """The text of the scan, as the OCR engine returns it."""
    r = subprocess.run(["tesseract", str(scan), "stdout", "--psm", "4"],
                       capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("tesseract failed: %s" % r.stderr.strip())
    return r.stdout


def parse(text):
    """The price list, the order and the lines ordered."""
    d = {"items": {}, "order": {}, "lines": [], "missing": []}
    for line in text.splitlines():
        m = re.match(r"^(.+?)\s+([\d.]+)\s+([\d.]+)\s+(\d+)\s*$", line.strip())
        if m and not m.group(1).strip().startswith("ITEM"):
            d["items"][m.group(1).strip()] = {
                "cost": float(m.group(2)), "retail": float(m.group(3)),
                "stock": int(m.group(4))}
    if not d["items"]:
        d["missing"].append("price list")
    m = re.search(r"ORDER\s+(\d+)", text)
    d["order"]["number"] = m.group(1) if m else None
    m = re.search(r"placed\s+(\d{1,2} \w+ \d{4})", text)
    d["order"]["placed"] = m.group(1) if m else None
    m = re.search(r"Lines:\s*(.+)", text)
    if m:
        for count, name in re.findall(r"(\d+)\s+([A-Za-z0-9 ]+?)(?:,|$)", m.group(1)):
            d["lines"].append((int(count), name.strip()))
    else:
        d["missing"].append("lines")
    for key in ("number", "placed"):
        if not d["order"][key]:
            d["missing"].append(key)
    return d


def match(d):
    """Each ordered line against the price list, with its margin."""
    out, problems = [], []
    for count, name in d["lines"]:
        hit = next((k for k in d["items"] if k.lower().startswith(name.lower()[:10])), None)
        if hit is None:
            problems.append("%s is not on the price list" % name)
            continue
        row = d["items"][hit]
        if row["stock"] < count:
            problems.append("%s: %d ordered, %d in stock" % (hit, count, row["stock"]))
        if row["retail"] <= row["cost"]:
            problems.append("%s: the retail price is not above the cost" % hit)
        out.append({"item": hit, "count": count, "cost": row["cost"],
                    "retail": row["retail"],
                    "margin": count * (row["retail"] - row["cost"])})
    return out, problems


def priced(orders_day, cost):
    """Orders a month and the hours they take, by hand and with a draft."""
    hand, with_it = HAND, DRAFT + REVIEW
    orders_month = orders_day * 22
    return {"orders_month": orders_month,
            "hours": (orders_month * hand / 60.0, orders_month * with_it / 60.0),
            "draft_cost": orders_month * cost,
            "problems": [] if REVIEW > 0 and with_it <= hand else
                        ["an order has no review, or costs more time"]}


def main():
    text = ocr(SCAN)
    d = parse(text)
    print("scan        %s → %d lines of text, tesseract" % (SCAN, len(text.splitlines())))
    if d["missing"]:
        print("check       FAILED — the scan did not yield: %s"
              % ", ".join(d["missing"]))
        raise SystemExit(1)
    lines, problems = match(d)
    print("price list  %d items, margin %0.2f to %0.2f a unit"
          % (len(d["items"]),
             min(v["retail"] - v["cost"] for v in d["items"].values()),
             max(v["retail"] - v["cost"] for v in d["items"].values())))
    print("order       %s, placed %s, %d lines"
          % (d["order"]["number"], d["order"]["placed"], len(lines)))
    revenue = sum(l["count"] * l["retail"] for l in lines)
    cost = sum(l["count"] * l["cost"] for l in lines)
    print("            revenue %.2f, cost %.2f, margin %.2f (%.0f per cent)"
          % (revenue, cost, revenue - cost,
             100.0 * (revenue - cost) / revenue if revenue else 0))
    print("check       order %s" % ("passed — every item ordered is on the list, "
          "the stock covers it and the retail price is above the cost"
          if not problems else "FAILED — " + "; ".join(problems)))
    p = priced(ORDERS_DAY, COST)
    print("shop        %d orders a day, %d a month" % (ORDERS_DAY, p["orders_month"]))
    print("  minutes an order      %d by hand, %d with a draft (%d drafted, %d reviewed)"
          % (HAND, DRAFT + REVIEW, DRAFT, REVIEW))
    print("  hours a month         %.1f → %.1f" % p["hours"])
    print("  margin a month     {:>9,.2f} net of {:.2f} of drafts".format(
        (revenue - cost) * p["orders_month"], p["draft_cost"]))
    print("check       shop %s" % ("passed — every drafted order is reviewed and the "
          "month is not longer than it was" if not p["problems"]
          else "FAILED — " + "; ".join(p["problems"])))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "scan": str(SCAN), "order": d["order"], "lines": lines,
        "revenue": revenue, "cost": cost,
        "margin_per_order": revenue - cost,
        "orders_a_month": p["orders_month"], "hours_a_month": list(p["hours"]),
        "problems": problems + p["problems"],
    }, indent=2) + "\n", encoding="utf-8")
    print("wrote       %s" % OUT)
    raise SystemExit(1 if problems or p["problems"] else 0)


if __name__ == "__main__":
    main()

"""Clean the orders, group the customers, find what sells together, and test it.

    python src/analysis.py data/online-retail.xlsx
"""
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
TEST_FROM = pd.Timestamp("2011-10-01")  # pairs are learned before this day and tested after it
LARGEST = 50  # orders with more products are stock lists for a shop and pair everything with everything


def load(path):
    d = pd.read_excel(path)
    d["InvoiceNo"], d["StockCode"] = d.InvoiceNo.astype(str), d.StockCode.astype(str).str.strip().str.upper()
    d["Description"] = d.Description.astype(str).str.strip()
    return d


def clean(raw):
    """Rows leave in this order. The table is written to results/cleaning.csv."""
    steps = [("Rows in the file", len(raw))]

    def keep(d, mask, name):
        steps.append((name, -int((~mask).sum())))
        return d[mask]

    d = keep(raw, ~raw.duplicated(), "Exact copies of another row")
    # An order that was cancelled in full is not a sale. A cancellation removes the latest earlier
    # line with the same customer, product and quantity.
    back = d[d.InvoiceNo.str.startswith("C") & d.CustomerID.notna()].sort_values("InvoiceDate")
    sold = d[~d.InvoiceNo.str.startswith("C") & (d.Quantity > 0) & d.CustomerID.notna()].sort_values("InvoiceDate")
    lines = {}
    for i, c, s, q, t in zip(sold.index, sold.CustomerID, sold.StockCode, sold.Quantity, sold.InvoiceDate):
        lines.setdefault((c, s, q), []).append((t, i))
    reversed_rows = set()
    for c, s, q, t in zip(back.CustomerID, back.StockCode, -back.Quantity, back.InvoiceDate):
        found = [x for x in lines.get((c, s, q), []) if x[0] <= t]
        if found:
            lines[(c, s, q)].remove(found[-1])
            reversed_rows.add(found[-1][1])
    d = keep(d, ~d.InvoiceNo.str.startswith("C"), "Cancellation rows")
    d = keep(d, ~d.index.isin(reversed_rows), "Sales that were later cancelled in full")
    d = keep(d, (d.Quantity > 0) & (d.UnitPrice > 0), "Stock corrections and items with no price")
    d = keep(d, d.StockCode.str.match(r"^\d{5}"), "Postage, fees and other codes that are not products")
    d = d.assign(Revenue=d.Quantity * d.UnitPrice)
    steps.append(("Product sales kept", len(d)))
    known = d[d.CustomerID.notna()].copy()
    known["CustomerID"] = known.CustomerID.astype(int)
    steps.append(("Of these, with a customer number", len(known)))
    return d, known, pd.DataFrame(steps, columns=["Step", "Rows"])


def group(row):
    if row.Orders == 1:
        return "New, one order" if row.Days_Since <= 90 else "One order, long ago"
    if row.Days_Since > 90:
        return "Regular, gone quiet" if row.Orders >= 5 else "Came back, then stopped"
    return "Regular" if row.Orders >= 5 else "Building the habit"


def customers(known):
    end = known.InvoiceDate.max().normalize() + pd.Timedelta(days=1)
    c = known.groupby("CustomerID").agg(
        Orders=("InvoiceNo", "nunique"), Revenue=("Revenue", "sum"),
        First=("InvoiceDate", "min"), Last=("InvoiceDate", "max"), Country=("Country", "first"))
    c["Days_Since"] = (end - c.Last.dt.normalize()).dt.days
    c["Group"] = c.apply(group, axis=1)
    return c


def pairs(d, names, min_orders=30):
    """Lift: how many times more often two products share an order than chance would give."""
    baskets = d.groupby("InvoiceNo").StockCode.agg(set)
    baskets = baskets[baskets.str.len() <= LARGEST]
    n, one, two = len(baskets), Counter(), Counter()
    for b in baskets:
        one.update(b)
    often = {s for s, k in one.items() if k >= min_orders}
    for b in baskets:
        two.update(combinations(sorted(b & often), 2))
    rows = []
    for (a, b), k in two.items():
        if k < min_orders:
            continue
        lift = k * n / (one[a] * one[b])
        rows.append((a, b, k, k / one[a], lift))
        rows.append((b, a, k, k / one[b], lift))
    r = pd.DataFrame(rows, columns=["Code", "With", "Orders", "Share", "Lift"])
    r = r[r.Lift >= 2].sort_values(["Code", "Share"], ascending=[True, False])
    r.insert(1, "Product", r.Code.map(names))
    r.insert(3, "Goes_With", r.With.map(names))
    return r


def test(known, d, names):
    """Learn on the months before October, then hide one product of each later order and guess it.

    Three guesses each. The comparison is the three best sellers, which is what a shop does with no data.
    """
    before, after = d[d.InvoiceDate < TEST_FROM], d[d.InvoiceDate >= TEST_FROM]
    rules = pairs(before, names).groupby("Code")
    known_rules = {code: list(zip(g.With, g.Share)) for code, g in rules}
    best = [s for s in before.groupby("StockCode").InvoiceNo.nunique().sort_values(ascending=False).index[:30]]
    hits = base = tried = 0
    for basket in after.groupby("InvoiceNo").StockCode.agg(lambda s: sorted(set(s))):
        if not 2 <= len(basket) <= 30:
            continue
        # The hidden product is chosen by its place in the list, so every run gives the same answer.
        hidden = basket[sum(map(ord, "".join(basket))) % len(basket)]
        shown = set(basket) - {hidden}
        score = Counter()
        for s in shown:
            for other, share in known_rules.get(s, []):
                if other not in shown:
                    score[other] += share
        guess = [s for s, _ in score.most_common(3)]
        top = [s for s in best if s not in shown][:3]
        tried += 1
        hits += hidden in (guess + [s for s in top if s not in guess])[:3]
        base += hidden in top
    return {"orders": tried, "pairs": hits / tried, "best_sellers": base / tried}


def main(path):
    RESULTS.mkdir(exist_ok=True)
    d, known, steps = clean(load(path))
    names = d.groupby("StockCode").Description.agg(lambda s: " ".join(s.mode()[0].title().replace("'S", "'s").split()).rstrip("."))
    c = customers(known)

    g = c.groupby("Group").agg(Customers=("Orders", "size"), Revenue=("Revenue", "sum"), Median_Spend=("Revenue", "median"), Median_Days_Since=("Days_Since", "median"))
    g["Customer_Share"], g["Revenue_Share"] = g.Customers / g.Customers.sum(), g.Revenue / g.Revenue.sum()
    g = g.sort_values("Revenue", ascending=False).round(4)

    ranked = c.Revenue.sort_values(ascending=False)
    # The file starts in December 2010, so a customer first seen then may be an old one. New customers
    # are counted from March, after three months without an order, and to June, so each has six months to return.
    new = c[(c.First >= "2011-03-01") & (c.First < "2011-06-10")]
    dates = known.drop_duplicates("InvoiceNo").sort_values("InvoiceDate").groupby("CustomerID").InvoiceDate
    gap = (dates.nth(1).set_axis(known.drop_duplicates("InvoiceNo").sort_values("InvoiceDate").loc[dates.nth(1).index].CustomerID) - c.First).dt.days
    steps_up = {k: float((c.Orders >= k + 1).sum() / (c.Orders >= k).sum()) for k in range(1, 6)}

    m = known.groupby(known.InvoiceDate.dt.to_period("M")).Revenue.sum()
    days = known.groupby(known.InvoiceDate.dt.to_period("M")).InvoiceDate.apply(lambda s: s.dt.date.nunique())
    month = pd.DataFrame({"Revenue": m.round(2), "Trading_Days": days, "Revenue_Per_Day": (m / days).round(2)})

    r = pairs(d, names)
    summary = {
        "sales": round(float(d.Revenue.sum())), "sales_known_customers": round(float(known.Revenue.sum())),
        "customers": len(c), "orders": int(known.InvoiceNo.nunique()), "products": int(d.StockCode.nunique()),
        "one_order": float((c.Orders == 1).mean()),
        "top_10_percent_share": float(ranked.iloc[: round(len(c) * 0.1)].sum() / ranked.sum()),
        "largest_customer_share": float(ranked.iloc[0] / ranked.sum()),
        "new_customers_march_to_june": len(new),
        "back_within_90_days": float((gap.reindex(new.index) <= 90).mean()),
        "back_within_180_days": float((gap.reindex(new.index) <= 180).mean()),
        "reach_next_order": steps_up,
        "test": test(known, d, names),
    }
    steps.to_csv(RESULTS / "cleaning.csv", index=False)
    g.to_csv(RESULTS / "customer_groups.csv")
    c.assign(Revenue=c.Revenue.round(2), First=c.First.dt.date, Last=c.Last.dt.date).to_csv(RESULTS / "customers.csv")
    month.to_csv(RESULTS / "revenue_by_month.csv", index_label="Month")
    r.groupby("Code").head(5).round(3).to_csv(RESULTS / "product_pairs.csv", index=False)
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    sales = d.groupby("StockCode").InvoiceNo.nunique()
    page = [{"n": names[k], "o": int(sales[k]), "w": [[names[w], round(s * 100), round(l, 1)] for w, s, l in zip(x.With, x.Share, x.Lift)][:5]}
            for k, x in r.groupby("Code")]
    page.sort(key=lambda p: -p["o"])
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "products.json").write_text(json.dumps(page, separators=(",", ":")))
    print(steps.to_string(index=False)); print(g.to_string()); print(month.to_string()); print(json.dumps(summary, indent=2))
    print(len(r) // 2, "pairs,", len(page), "products on the page")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "data" / "online-retail.xlsx")

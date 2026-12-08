"""Non-additive facts: sum the parts, then divide (The Data Warehouse Toolkit, p. 78).

Part 1 reproduces the book's unit-price example. Part 2 runs the same mistake
on gross margin over a small, made-up retail fact table in an in-memory SQLite
database, so the wrong and right SQL sit side by side. Standard library only;
nothing is written to disk.
"""
import sqlite3

db = sqlite3.connect(":memory:")


def q(sql, *args):
    return db.execute(sql, args).fetchall()


# ---------------------------------------------------------------- part 1: the book
db.execute("CREATE TABLE line (qty INTEGER, unit_price REAL, dollars REAL)")
db.executemany("INSERT INTO line VALUES (?, ?, ?)", [(1, 1.00, 1.00), (4, 0.50, 2.00)])
(qty, dollars, price_sum, price_avg, weighted), = q(
    "SELECT SUM(qty), SUM(dollars), SUM(unit_price), AVG(unit_price), SUM(dollars) / SUM(qty) FROM line")

print("Book example: 1 widget at $1.00 and 4 widgets at $0.50 (p. 78)")
print(f"  SUM(qty)                       {qty:>8}   additive: right")
print(f"  SUM(dollars)                   {dollars:>8.2f}   additive: right")
print(f"  SUM(unit_price)                {price_sum:>8.2f}   meaningless")
print(f"  AVG(unit_price)                {price_avg:>8.2f}   wrong: each line counts once")
print(f"  SUM(dollars) / SUM(qty)        {weighted:>8.2f}   right: weighted by quantity")

# ---------------------------------------------------- part 2: gross margin, vault data
# One row per store and day. A small store with high margins and a large store
# with thin ones: the two kinds of average disagree most in exactly this case.
rows = [
    # store, day, revenue, cost
    ("Corner", 1, 200.0, 100.0),
    ("Corner", 2, 300.0, 210.0),
    ("Mega", 1, 9000.0, 8100.0),
    ("Mega", 2, 11000.0, 9350.0),
]
db.execute("CREATE TABLE sales (store TEXT, day INTEGER, revenue REAL, cost REAL)")
db.executemany("INSERT INTO sales VALUES (?, ?, ?, ?)", rows)
# The stored row-level ratio is what tempts people to average it.
db.execute("ALTER TABLE sales ADD COLUMN margin REAL")
db.execute("UPDATE sales SET margin = (revenue - cost) / revenue")

print()
print("Gross margin over four store-day rows (vault data)")
print(f"  {'store':<7}{'day':>4}{'revenue':>10}{'cost':>9}{'profit':>9}{'margin':>9}")
for store, day, rev, cost, margin in q("SELECT store, day, revenue, cost, margin FROM sales ORDER BY store, day"):
    print(f"  {store:<7}{day:>4}{rev:>10,.0f}{cost:>9,.0f}{rev - cost:>9,.0f}{margin:>9.1%}")

(sum_m, avg_m, right), = q(
    "SELECT SUM(margin), AVG(margin), (SUM(revenue) - SUM(cost)) / SUM(revenue) FROM sales")
print()
print("  Whole table")
print(f"    SUM(margin)                 {sum_m:>7.1%}   meaningless")
print(f"    AVG(margin)                 {avg_m:>7.1%}   wrong: a $200 day weighs as much as an $11,000 day")
print(f"    SUM(profit) / SUM(revenue)  {right:>7.1%}   right: ratio of the sums")

print()
print("  By store: the rule holds on every slice, not just the total")
for store, avg_s, right_s in q(
        "SELECT store, AVG(margin), (SUM(revenue) - SUM(cost)) / SUM(revenue) FROM sales GROUP BY store ORDER BY store"):
    print(f"    {store:<7} AVG(margin) {avg_s:>6.1%}   ratio of sums {right_s:>6.1%}")

print()
print("Interpretation")
print("  Quantities, dollars and profit are additive; unit price and margin are not.")
print("  Store the numerator and denominator, and divide after summing (p. 78).")
print("  The store rows are the vault's toy data, not figures from the book.")

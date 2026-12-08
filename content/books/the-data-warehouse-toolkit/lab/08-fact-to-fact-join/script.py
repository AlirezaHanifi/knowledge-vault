"""Fact-to-fact joins versus drill across (The Data Warehouse Toolkit, pp. 130-131, 259-260).

Two fact tables share a customer dimension: solicitations and responses. Joining
both to the customer in one SELECT (many-to-one-to-many) multiplies rows, and no
mix of inner and outer joins fixes it. Drilling across — one query per fact
table, then an outer join of the two answer sets on the conformed customer — gives
the right totals. The rows are the vault's toy data in an in-memory SQLite
database; nothing is written to disk.
"""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE customer_dim (customer_key INTEGER PRIMARY KEY, customer_name TEXT);
CREATE TABLE solicitation_fact (customer_key INTEGER, solicitation_day INTEGER, solicitation_cost REAL);
CREATE TABLE response_fact (customer_key INTEGER, response_day INTEGER, response_amount REAL);
INSERT INTO customer_dim VALUES (1, 'Ana'), (2, 'Ben'), (3, 'Cara'), (4, 'Dev');
-- Ana: three mailings, two replies. Ben: two mailings, no reply.
-- Cara: one of each. Dev: a reply with no mailing (p. 259 allows both gaps).
INSERT INTO solicitation_fact VALUES (1, 1, 2), (1, 5, 2), (1, 9, 2), (2, 1, 2), (2, 5, 2), (3, 1, 2);
INSERT INTO response_fact VALUES (1, 3, 30), (1, 11, 30), (3, 4, 20), (4, 6, 40);
""")


def rows(sql):
    return db.execute(sql).fetchall()


def show(title, result, note=""):
    print(title + (f"  [{note}]" if note else ""))
    print(f"  {'customer':<9}{'mailings':>9}{'cost':>7}{'replies':>9}{'amount':>8}")
    tot = [0, 0, 0, 0]
    for name, n_s, cost, n_r, amt in result:
        vals = [n_s or 0, cost or 0, n_r or 0, amt or 0]
        tot = [a + b for a, b in zip(tot, vals)]
        print(f"  {name:<9}{vals[0]:>9}{vals[1]:>7.0f}{vals[2]:>9}{vals[3]:>8.0f}")
    print(f"  {'total':<9}{tot[0]:>9}{tot[1]:>7.0f}{tot[2]:>9}{tot[3]:>8.0f}")
    print()
    return tot


AGG = "COUNT(s.solicitation_day), SUM(s.solicitation_cost), COUNT(r.response_day), SUM(r.response_amount)"

(n_s, cost), = rows("SELECT COUNT(*), SUM(solicitation_cost) FROM solicitation_fact")
(n_r, amt), = rows("SELECT COUNT(*), SUM(response_amount) FROM response_fact")
truth = [n_s, cost, n_r, amt]
print("Each fact table on its own (the truth)")
print(f"  solicitations: {n_s} rows, cost {cost:.0f}; responses: {n_r} rows, amount {amt:.0f}")
print()

inner = show("1. One SELECT, inner joins through the customer", rows(f"""
    SELECT c.customer_name, {AGG} FROM customer_dim c
    JOIN solicitation_fact s ON s.customer_key = c.customer_key
    JOIN response_fact r ON r.customer_key = c.customer_key
    GROUP BY c.customer_name ORDER BY c.customer_name"""), "wrong")

outer = show("2. One SELECT, left outer joins from the customer", rows(f"""
    SELECT c.customer_name, {AGG} FROM customer_dim c
    LEFT JOIN solicitation_fact s ON s.customer_key = c.customer_key
    LEFT JOIN response_fact r ON r.customer_key = c.customer_key
    GROUP BY c.customer_name ORDER BY c.customer_name"""), "wrong")

hack = show("3. Same outer joins with COUNT(DISTINCT) and SUM(DISTINCT)", rows("""
    SELECT c.customer_name, COUNT(DISTINCT s.rowid), SUM(DISTINCT s.solicitation_cost),
           COUNT(DISTINCT r.rowid), SUM(DISTINCT r.response_amount) FROM customer_dim c
    LEFT JOIN solicitation_fact s ON s.customer_key = c.customer_key
    LEFT JOIN response_fact r ON r.customer_key = c.customer_key
    GROUP BY c.customer_name ORDER BY c.customer_name"""), "counts right, sums wrong")

# Drill across: one query per business process, grouped by the conformed attribute...
sol = {name: (n, cost) for name, n, cost in rows("""
    SELECT c.customer_name, COUNT(*), SUM(s.solicitation_cost) FROM solicitation_fact s
    JOIN customer_dim c ON c.customer_key = s.customer_key GROUP BY c.customer_name""")}
resp = {name: (n, amt) for name, n, amt in rows("""
    SELECT c.customer_name, COUNT(*), SUM(r.response_amount) FROM response_fact r
    JOIN customer_dim c ON c.customer_key = r.customer_key GROUP BY c.customer_name""")}
# ...then a full outer join of the two small answer sets, here in the application (p. 131).
merged = [(name, *sol.get(name, (0, 0)), *resp.get(name, (0, 0))) for name in sorted(set(sol) | set(resp))]
drill = show("4. Drill across: two queries, then a full outer join on customer name", merged, "right")

print("Totals: mailings, cost, replies, amount")
for label, t in [("truth", truth), ("1 inner joins", inner), ("2 outer joins", outer),
                 ("3 DISTINCT", hack), ("4 drill across", drill)]:
    print(f"  {label:<16}{t[0]:>4}{t[1]:>6.0f}{t[2]:>4}{t[3]:>6.0f}")
print()
print("Interpretation")
print("  Ana has 3 mailings x 2 replies = 6 joined rows, so every fact of hers counts 2 or 3 times.")
print("  Inner joins also drop Ben (no reply) and Dev (no mailing).")
print("  DISTINCT rescues the counts but collapses equal amounts: Ana's two $30 replies")
print("  become one, and every customer's $2 mailings sum to $2.")
print("  The customers and amounts are the vault's toy data, not figures from the book.")

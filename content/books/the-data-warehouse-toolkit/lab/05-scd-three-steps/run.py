#!/usr/bin/env python3
"""Slowly changing dimensions in three steps, with support falling away: a finished type 1 overwrite,
a type 2 load with three gaps, and a late change to write from its rules alone.

    python3 run.py              # your SQL, in steps/
    python3 run.py --solution   # one answer, in solution/

Each step starts from its own fresh in-memory SQLite database, so a mistake in one does not spoil the
next. The Kimball Toolkit, pp. 149-153 (type 1, type 2, type 1 attributes in type 2 dimensions) and
pp. 67, 479 (late changes). Rows and checks are the vault's own. Python standard library only.
"""
import re
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
END = "9999-12-31"
DAY = timedelta(days=1)

SCHEMA = """
CREATE TABLE product_dim (product_key INTEGER PRIMARY KEY, sku TEXT, product_name TEXT, department TEXT,
    package TEXT, introduced TEXT, row_effective TEXT, row_expiration TEXT, current_flag TEXT);
CREATE TABLE sales_fact (sale_id INT, sale_date TEXT, product_key INT, amount INT);
CREATE TABLE sales_stage (sale_id INT, sale_date TEXT, sku TEXT, amount INT);
CREATE TABLE product_change (sku TEXT, department TEXT, package TEXT, change_date TEXT);
CREATE TABLE late_change (sku TEXT, effective_date TEXT, department TEXT);
CREATE TABLE intro_correction (sku TEXT, introduced TEXT);
"""

PRODUCTS = [  # steps 1 and 2: one version each
    (1, "ABC922-Z", "IntelliKidz", "Education", "Box", "2024-12-15", "2025-01-01", END, "Current"),
    (2, "MATH-7", "MathPro", "Education", "Box", "2024-11-01", "2025-01-01", END, "Current"),
    (3, "PLAN-3", "PlanBee", "Strategy", "Box", "2024-10-01", "2025-01-01", END, "Current"),
]
SALES_2025 = [(1, "2025-03-10", 1, 500), (2, "2025-11-20", 1, 300), (3, "2025-05-02", 2, 200),
              (4, "2025-08-14", 3, 400)]
CHANGES = [("ABC922-Z", "Strategy", "Box", "2026-02-01"),       # moves to another department
           ("MATH-7", "Education", "Box", "2026-02-01"),        # sent again, nothing changed
           ("PLAN-3", "Strategy", "Download", "2026-02-01")]    # only the package changed
STAGE = [(101, "2026-01-15", "ABC922-Z", 100), (102, "2026-01-31", "ABC922-Z", 60),
         (103, "2026-02-01", "ABC922-Z", 80), (104, "2026-02-10", "ABC922-Z", 40),
         (105, "2026-02-05", "MATH-7", 70), (106, "2026-01-31", "PLAN-3", 50),
         (107, "2026-02-01", "PLAN-3", 90)]

HISTORY = [  # step 3: ABC922-Z already has three versions
    (1, "ABC922-Z", "IntelliKidz", "Education", "Box", "2024-12-15", "2025-01-01", "2025-05-31", "Expired"),
    (2, "MATH-7", "MathPro", "Education", "Box", "2024-11-01", "2025-01-01", END, "Current"),
    (3, "ABC922-Z", "IntelliKidz", "Education", "Download", "2024-12-15", "2025-06-01", "2025-09-30", "Expired"),
    (4, "ABC922-Z", "IntelliKidz", "Strategy", "Download", "2024-12-15", "2025-10-01", END, "Current"),
]
HISTORY_SALES = [(1, "2025-02-28", 1, 100), (2, "2025-03-01", 1, 200), (3, "2025-05-31", 1, 300),
                 (4, "2025-06-01", 3, 400), (5, "2025-07-15", 3, 500), (6, "2025-10-01", 4, 600),
                 (7, "2025-05-20", 2, 700)]
LATE = [("ABC922-Z", "2025-03-01", "Games"),       # inside the first version's range
        ("MATH-7", "2025-05-15", "Education")]     # says what we already know
CORRECTION = [("ABC922-Z", "2024-01-15")]
# What was true, per the rows above: (sku, from, department, package)
TRUTH = [("ABC922-Z", "2025-01-01", "Education", "Box"), ("ABC922-Z", "2025-03-01", "Games", "Box"),
         ("ABC922-Z", "2025-06-01", "Games", "Download"), ("ABC922-Z", "2025-10-01", "Strategy", "Download"),
         ("MATH-7", "2025-01-01", "Education", "Box")]


def fresh(step):
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    fill = lambda table, rows: db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(rows[0]))})", rows)
    if step == 3:
        fill("product_dim", HISTORY), fill("sales_fact", HISTORY_SALES)
        fill("late_change", LATE), fill("intro_correction", CORRECTION)
    else:
        fill("product_dim", PRODUCTS), fill("sales_fact", SALES_2025), fill("product_change", CHANGES)
        if step == 2:
            fill("sales_stage", STAGE)
    return db


def versions(db):
    return db.execute("SELECT sku, coalesce(row_effective, 'NULL'), coalesce(row_expiration, 'NULL'), department, package, current_flag, introduced,"
                      " product_key FROM product_dim ORDER BY sku, row_effective, product_key").fetchall()


def state(db):
    return versions(db), db.execute("SELECT * FROM sales_fact ORDER BY 1, 2, 3").fetchall()


def report(db):
    return db.execute("SELECT substr(f.sale_date, 1, 4), d.department, sum(f.amount) FROM sales_fact f"
                      " JOIN product_dim d USING (product_key) GROUP BY 1, 2 ORDER BY 1, 2").fetchall()


def show_versions(db):
    print(f"  {'key':<5}{'sku':<10}{'department':<12}{'package':<10}{'effective':<12}{'expiration':<12}flag")
    for sku, start, end, dept, pack, flag, _, key in versions(db):
        print(f"  {key!s:<5}{sku!s:<10}{dept!s:<12}{pack!s:<10}{start!s:<12}{end!s:<12}{flag}")


def range_symptom(db):
    """The first overlap, gap or open end among the versions of each product."""
    by_sku = {}
    for sku, start, end, *_ in versions(db):
        by_sku.setdefault(sku, []).append((start, end))
    for sku, spans in by_sku.items():
        if spans[0][0] != "2025-01-01":
            return f"{sku}: history starts on {spans[0][0]}, sales go back to 2025-01-01"
        for (a, b), (c, d) in zip(spans, spans[1:]):
            expected = str(date.fromisoformat(b) + DAY) if b and b < END else None
            if c != expected:
                kind = "overlap" if expected is None or c < expected else "leave a gap"
                return f"{sku}: {a}..{b} and {c}..{d} {kind}"
        if spans[-1][1] != END:
            return f"{sku}: nothing covers the days after {spans[-1][1]}"


def current_symptom(db):
    for sku, in db.execute("SELECT DISTINCT sku FROM product_dim ORDER BY 1"):
        ends = [r[0] for r in db.execute("SELECT row_expiration FROM product_dim WHERE sku = ?"
                                         " AND current_flag = 'Current'", (sku,))]
        if ends != [END]:
            return f"{sku}: {len(ends)} rows flagged 'Current', ending {ends}; expected one, ending {END}"


def sale_symptom(db, sales):
    """Every sale is loaded once and its key is the one version of its product valid that day."""
    for sale_id, day, sku in sales:
        keys = [r[0] for r in db.execute("SELECT product_key FROM sales_fact WHERE sale_id = ?", (sale_id,))]
        valid = [r[0] for r in db.execute("SELECT product_key FROM product_dim WHERE sku = ?"
                                          " AND ? BETWEEN row_effective AND row_expiration", (sku, day))]
        if len(valid) != 1:
            return f"sale {sale_id} ({sku}, {day}) falls in {len(valid)} versions, keys {valid}"
        if keys != valid:
            return f"sale {sale_id} ({sku}, {day}) is stored with keys {keys}; the version of that day is {valid[0]}"


def count_symptom(db, expected):
    for sku, want in expected.items():
        got = db.execute("SELECT count(*) FROM product_dim WHERE sku = ?", (sku,)).fetchone()[0]
        if got != want:
            return f"{sku} has {got} versions, expected {want}"


def rerun_symptom(db, sql):
    before = state(db)
    db.executescript(sql)
    after = state(db)
    for name, old, new in zip(("product_dim", "sales_fact"), before, after):
        if old != new:
            return f"second run: {name} had {len(old)} rows, now {len(new)}" if len(old) != len(new) \
                else f"second run changed rows of {name}"


def step1(db, sql):
    before = report(db)
    facts = state(db)[1]
    db.executescript(sql)
    after = report(db)
    print("  sales of 2025 by department, the same query twice")
    print(f"  {'department':<12}{'before':>8}{'after':>8}")
    old, new = ({d: a for _, d, a in r} for r in (before, after))
    for dept in sorted(old.keys() | new.keys()):
        print(f"  {dept:<12}{old.get(dept, 0):>8}{new.get(dept, 0):>8}")
    return [("the facts are untouched", None if state(db)[1] == facts else "sales_fact changed"),
            ("one row per product, no history kept", count_symptom(db, {"ABC922-Z": 1, "MATH-7": 1, "PLAN-3": 1})),
            ("running it again changes nothing", rerun_symptom(db, sql))]


def step2(db, sql):
    old = [r for r in report(db) if r[0] == "2025"]
    db.executescript(sql)
    show_versions(db)
    print(f"\n  {'year':<6}{'department':<12}{'amount':>8}")
    for year, dept, amount in report(db):
        print(f"  {year:<6}{dept!s:<12}{amount:>8}")
    now = [r for r in report(db) if r[0] == "2025"]
    current = {r[0]: r[1:3] for r in db.execute(
        "SELECT sku, department, package FROM product_dim WHERE current_flag = 'Current'")}
    stale = next((f"{sku}: the current row says {current.get(sku)}, the source says {(d, p)}"
                  for sku, d, p, _ in CHANGES if current.get(sku) != (d, p)), None)
    sales = [(i, day, {1: "ABC922-Z", 2: "MATH-7", 3: "PLAN-3"}[k]) for i, day, k, _ in SALES_2025]
    return [("ranges have no overlap and no gap", range_symptom(db)),
            ("one current row per product", current_symptom(db)),
            ("the current row has what the source sent", stale),
            ("no new version when nothing changed", count_symptom(db, {"ABC922-Z": 2, "MATH-7": 1, "PLAN-3": 2})),
            ("each sale points at the version of its day", sale_symptom(db, sales + [r[:3] for r in STAGE])),
            ("the 2025 report reads as it did before", None if now == old else f"was {old}, now {now}"),
            ("running it again changes nothing", rerun_symptom(db, sql))]


def step3(db, sql):
    keys = {r[7]: r[:2] for r in versions(db)}
    db.executescript(sql)
    show_versions(db)
    rows = versions(db)
    wrong = None
    for sku, start, dept, pack in TRUTH:
        later = [s for k, s, *_ in TRUTH if k == sku and s > start]
        last = str(date.fromisoformat(min(later)) - DAY) if later else "2026-12-31"
        for day in (start, last):
            got = [(r[3], r[4]) for r in rows if r[0] == sku and r[1] <= day <= r[2]]
            if got != [(dept, pack)] and not wrong:
                wrong = f"{sku} on {day}: the dimension says {got}, true was {(dept, pack)}"
    sku_of = {r[0]: r[1] for r in HISTORY}
    sales = [(i, day, sku_of[k]) for i, day, k, _ in HISTORY_SALES]
    dates = {sku: sorted({str(r[6]) for r in rows if r[0] == sku}) for sku in ("ABC922-Z", "MATH-7")}
    expected = {"ABC922-Z": ["2024-01-15"], "MATH-7": ["2024-11-01"]}
    moved = next((f"key {k} was {v}, now {[r[:2] for r in rows if r[7] == k]}" for k, v in keys.items()
                  if [r[0] for r in rows if r[7] == k] != [v[0]] or
                  [r[1] for r in rows if r[7] == k] != [v[1]]), None)
    return [("ranges have no overlap and no gap", range_symptom(db)),
            ("one current row per product", current_symptom(db)),
            ("each date has the values that were true", wrong),
            ("no new version when nothing changed", count_symptom(db, {"MATH-7": 1, "ABC922-Z": 4})),
            ("existing versions keep their surrogate keys", moved),
            ("each sale points at the version of its day", sale_symptom(db, sales)),
            ("the corrected introduction date is on every version",
             None if dates == expected else f"introduced is {dates}, expected {expected}"),
            ("running it again changes nothing", rerun_symptom(db, sql))]


STEPS = [("1_type1", "type 1, overwrite", step1, 3), ("2_type2", "type 2, new row", step2, 7),
         ("3_late_change", "late change and correction", step3, 8)]


def main():
    folder = HERE / ("solution" if "--solution" in sys.argv[1:] else "steps")
    passed, total = 0, sum(s[3] for s in STEPS)
    print(f"sql: {folder.name}/")
    for number, (name, title, step, _) in enumerate(STEPS, 1):
        print(f"\nStep {number}: {title}")
        sql = (folder / f"{name}.sql").read_text(encoding="utf-8")
        code = re.sub(r"--[^\n]*|/\*.*?\*/", "", sql, flags=re.S)
        if not code.strip():
            print(f"  {folder.name}/{name}.sql has no SQL yet. The rules are in its comments.")
            break
        if "___" in code:
            print(f"  {folder.name}/{name}.sql still has {code.count('___')} gaps (___). Fill them, then run again.")
            break
        try:
            checks = step(fresh(number), sql)
        except (sqlite3.Error, sqlite3.Warning, TypeError, ValueError, KeyError) as error:
            checks = [("the SQL runs and leaves readable rows", f"{type(error).__name__}: {error}")]
        print()
        for label, symptom in checks:
            print(f"  [{'FAIL' if symptom else 'pass'}] {label}")
            if symptom:
                print(f"         {symptom}")
            else:
                passed += 1
    print(f"\n{passed} of {total} checks pass.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())

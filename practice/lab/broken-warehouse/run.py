#!/usr/bin/env python3
"""A small warehouse with faults in its SQL: repair models/*.sql until Gold agrees with the source.

Six nightly runs load a source database into Bronze (append only) with a cursor on update_date, then run
the three SQL files over Silver and Gold. On the way the usual things happen: a load dies half way and is
retried, an amount is corrected, a batch arrives late, a row is deleted at the source, a customer changes
segment, and someone clears a finished task. The checker compares Gold with the source and prints symptoms.

    python3 run.py              # your SQL, in models/
    python3 run.py --solution   # one repaired version, in solution/

Python standard library only (sqlite3); seeded, so every run prints the same numbers.
"""
import random
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DAYS = ["2026-11-27", "2026-11-28", "2026-11-29", "2026-11-30", "2026-12-01", "2026-12-02"]

SCHEMA = """
CREATE TABLE bronze_payments  (id INT, customer_id INT, amount INT, paid_at TEXT, update_date TEXT, loaded_on TEXT);
CREATE TABLE bronze_customers (customer_id INT, segment TEXT, update_date TEXT, loaded_on TEXT);
CREATE TABLE source_payment_keys (id INT);                 -- every key alive at the source, refreshed by each run
CREATE TABLE silver_payments  (id INT, customer_id INT, amount INT, paid_at TEXT);
CREATE TABLE silver_customers (customer_id INT, segment TEXT, valid_from TEXT, valid_to TEXT);
CREATE TABLE gold_daily_sales (day TEXT, segment TEXT, payments INT, amount INT);
"""


class Source:
    """The product's database: it holds only the latest state of each row, as real ones do."""

    def __init__(self):
        self.rng = random.Random(7)
        self.payments, self.customers, self.segment_log = {}, {}, []
        for c in range(1, 7):
            self.set_segment(c, "vip" if c == 1 else "standard", "2026-11-01 00:00")

    def set_segment(self, customer, segment, at):
        self.customers[customer] = (segment, at)
        self.segment_log.append((customer, segment, at))

    def pay(self, day, n, arrives=None):
        for _ in range(n):
            pid = len(self.payments) + 1
            at = f"{day} {self.rng.randrange(8, 22):02d}:{self.rng.randrange(60):02d}"
            self.payments[pid] = [self.rng.randrange(1, 7), self.rng.randrange(10, 100) * 10, at, arrives or at]

    def segment_at(self, customer, at):
        return [s for c, s, since in self.segment_log if c == customer and since <= at][-1]

    def truth(self):
        """What Gold should say: each living payment on its own day, under the segment of that moment."""
        out = {}
        for customer, amount, at, _ in self.payments.values():
            n, total = out.get((at[:10], self.segment_at(customer, at)), (0, 0))
            out[at[:10], self.segment_at(customer, at)] = (n + 1, total + amount)
        return out


def happen(src, day):
    """What the business does on this day."""
    src.pay(day, 8)
    if day == "2026-11-30":
        src.payments[10][1] += 500                                      # a corrected amount, two days later
        src.payments[10][3] = f"{day} 23:00"
        src.set_segment(3, "vip", f"{day} 12:00")
    if day == "2026-12-01":
        src.pay("2026-11-28", 3, arrives=f"{day} 06:00")                # the partner's late batch
    if day == "2026-12-02":
        src.deleted = src.payments.pop(5)                               # a hard delete, no update_date to see


def load(db, src, day, cursor):
    """The loader: append whatever update_date moved past the cursor. On 29 November it dies half way."""
    rows = [(pid, *p, day) for pid, p in src.payments.items() if p[3] > cursor]
    if day == "2026-11-29":
        db.executemany("INSERT INTO bronze_payments VALUES (?,?,?,?,?,?)", rows[:len(rows) // 2])  # …and is retried
    db.executemany("INSERT INTO bronze_payments VALUES (?,?,?,?,?,?)", rows)
    db.executemany("INSERT INTO bronze_customers VALUES (?,?,?,?)",
                   [(c, s, at, day) for c, (s, at) in src.customers.items() if at > cursor])
    db.execute("DELETE FROM source_payment_keys")
    db.executemany("INSERT INTO source_payment_keys VALUES (?)", [(pid,) for pid in src.payments])


def transform(db, models, day):
    for name in ("1_silver_payments", "2_silver_customers", "3_gold_daily_sales"):
        sql = (models / f"{name}.sql").read_text(encoding="utf-8")
        statement = ""
        for line in sql.splitlines(True):
            statement += line
            if sqlite3.complete_statement(statement):
                body = "\n".join(l for l in statement.splitlines() if not l.lstrip().startswith("--")).strip()
                if body:
                    db.execute(statement, {"run_day": day} if ":run_day" in body else {})
                statement = ""


def gold(db):
    return db.execute("SELECT day, segment, payments, amount FROM gold_daily_sales ORDER BY 1, 2").fetchall()


def main():
    models = HERE / ("solution" if "--solution" in sys.argv[1:] else "models")
    db, src, cursor = sqlite3.connect(":memory:"), Source(), ""
    db.executescript(SCHEMA)
    for day in DAYS:
        happen(src, day)
        load(db, src, day, cursor)
        cursor = f"{day} 23:59"
        transform(db, models, day)
        if day == "2026-11-30":
            transform(db, models, day)                                  # someone clears the finished task
    truth, rows = src.truth(), gold(db)

    print(f"models: {models.name}/\n")
    print(f"{'day':<12}{'source':>8}{'gold':>8}{'diff':>8}")
    for day in DAYS:
        want = sum(a for (d, _), (_, a) in truth.items() if d == day)
        got = sum(r[3] for r in rows if r[0] == day)
        print(f"{day:<12}{want:>8}{got:>8}{got - want:>+8}" if got != want else f"{day:<12}{want:>8}{got:>8}{'ok':>8}")

    keys = [r[:2] for r in rows]
    before = rows
    transform(db, models, DAYS[-1])
    checks = [
        ("one row per day and segment", len(keys) == len(set(keys))),
        ("number of payments matches the source", sum(r[2] for r in rows) == sum(n for n, _ in truth.values())),
        ("total amount matches the source", sum(r[3] for r in rows) == sum(a for _, a in truth.values())),
        ("every day and segment matches the source", {r[:2]: r[2:] for r in rows} == truth and len(keys) == len(truth)),
        ("running the last night again changes nothing", gold(db) == before),
    ]
    print()
    for name, ok in checks:
        print(f"[{'pass' if ok else 'FAIL'}] {name}")
    failed = sum(not ok for _, ok in checks)
    print(f"\n{len(checks) - failed} of {len(checks)} checks pass.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

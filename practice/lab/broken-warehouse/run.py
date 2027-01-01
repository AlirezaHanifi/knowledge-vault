#!/usr/bin/env python3
"""A small warehouse with faults in its SQL: repair models/*.sql until Gold agrees with the source.

Six nightly runs load a source database into Bronze (append only) with a cursor on update_date, then run
the three SQL files over Silver and Gold. On the way the usual things happen: a load dies half way and is
retried, an amount is corrected, a batch arrives late, a row is deleted at the source, a customer changes
segment, and someone clears a finished task. The checker compares Gold with the source and prints symptoms.

Round 2 runs the same three files over four other nights. November is closed: its numbers are published and
Bronze no longer holds the rows behind them. And one night the list of source keys arrives half empty.

    python3 run.py                        # your SQL, in models/
    python3 run.py --round 2              # the same files, on harder nights
    python3 run.py [--round 2] --solution # one repaired version, in solution/ or solution-round2/

Python standard library only (sqlite3); seeded, so every run prints the same numbers.
"""
import random
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DAYS = ["2026-11-27", "2026-11-28", "2026-11-29", "2026-11-30", "2026-12-01", "2026-12-02"]
DAYS_2 = ["2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04"]
PUBLISHED = [("2026-11-28", "standard", 9, 5230), ("2026-11-29", "standard", 7, 3980),
             ("2026-11-29", "vip", 2, 1410), ("2026-11-30", "standard", 8, 4650)]   # round 2: the closed month

SCHEMA = """
CREATE TABLE bronze_payments  (id INT, customer_id INT, amount INT, paid_at TEXT, update_date TEXT, loaded_on TEXT);
CREATE TABLE bronze_customers (customer_id INT, segment TEXT, update_date TEXT, loaded_on TEXT);
CREATE TABLE source_payment_keys (id INT);                 -- every key alive at the source, refreshed by each run
CREATE TABLE silver_payments  (id INT, customer_id INT, amount INT, paid_at TEXT);
CREATE TABLE silver_customers (customer_id INT, segment TEXT, valid_from TEXT, valid_to TEXT);
CREATE TABLE gold_daily_sales (day TEXT, segment TEXT, payments INT, amount INT);
-- for round 2 (in round 1 nothing is closed and the list of keys is always whole)
CREATE TABLE closed_months (month TEXT);                   -- published: their rows in Gold may not change
CREATE TABLE source_key_count (keys INT);                  -- count(*) at the source when the list was asked for
CREATE TABLE silver_deleted_payments (id INT, seen_on TEXT);          -- yours to fill: deletions you know of
CREATE TABLE gold_after_close (id INT, day TEXT, amount INT);         -- yours to fill: rows too late for a closed month
"""


class Source:
    """The product's database: it holds only the latest state of each row, as real ones do."""

    def __init__(self):
        self.rng = random.Random(7)
        self.payments, self.customers, self.segment_log, self.last_id = {}, {}, [], 0
        for c in range(1, 7):
            self.set_segment(c, "vip" if c == 1 else "standard", "2026-11-01 00:00")

    def set_segment(self, customer, segment, at):
        self.customers[customer] = (segment, at)
        self.segment_log.append((customer, segment, at))

    def pay(self, day, n, arrives=None):
        for _ in range(n):
            self.last_id += 1
            at = f"{day} {self.rng.randrange(8, 22):02d}:{self.rng.randrange(60):02d}"
            self.payments[self.last_id] = [self.rng.randrange(1, 7), self.rng.randrange(10, 100) * 10, at, arrives or at]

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


def happen_2(src, day):
    """Round 2: what the business does on this day."""
    src.pay(day, 8)
    if day == "2026-12-02":
        src.deleted = src.payments.pop(3)                               # a hard delete; tonight's key list shows it
        src.set_segment(2, "vip", f"{day} 12:00")
    if day == "2026-12-03":
        src.pay("2026-11-28", 2, arrives=f"{day} 06:00")                # late rows of a month that is closed
        src.pay("2026-12-01", 1, arrives=f"{day} 06:00")                # and one of a month that is not


def load(db, src, day, cursor, whole_list=True):
    """The loader: append whatever update_date moved past the cursor. On 29 November it dies half way."""
    rows = [(pid, *p, day) for pid, p in src.payments.items() if p[3] > cursor]
    if day == "2026-11-29":
        db.executemany("INSERT INTO bronze_payments VALUES (?,?,?,?,?,?)", rows[:len(rows) // 2])  # …and is retried
    db.executemany("INSERT INTO bronze_payments VALUES (?,?,?,?,?,?)", rows)
    db.executemany("INSERT INTO bronze_customers VALUES (?,?,?,?)",
                   [(c, s, at, day) for c, (s, at) in src.customers.items() if at > cursor])
    db.execute("DELETE FROM source_payment_keys")
    keys = [(pid,) for pid in src.payments]
    db.executemany("INSERT INTO source_payment_keys VALUES (?)", keys if whole_list else keys[:len(keys) // 2])
    db.execute("DELETE FROM source_key_count")
    db.execute("INSERT INTO source_key_count VALUES (?)", (len(keys),))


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


def report(checks):
    print()
    for name, ok in checks:
        print(f"[{'pass' if ok else 'FAIL'}] {name}")
    failed = sum(not ok for _, ok in checks)
    print(f"\n{len(checks) - failed} of {len(checks)} checks pass.")
    return 1 if failed else 0


def compare(days, want, rows):
    """One line per day: what Gold should hold, what it holds, and the difference."""
    print(f"{'day':<12}{'source':>8}{'gold':>8}{'diff':>8}")
    for day in days:
        a, b = sum(v[1] for (d, _), v in want.items() if d == day), sum(r[3] for r in rows if r[0] == day)
        print(f"{day:<12}{a:>8}{b:>8}" + (f"{'ok':>8}" if a == b else f"{b - a:>+8}"))


def round_1(models):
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
    compare(DAYS, truth, rows)

    keys = [r[:2] for r in rows]
    transform(db, models, DAYS[-1])
    return report([
        ("one row per day and segment", len(keys) == len(set(keys))),
        ("number of payments matches the source", sum(r[2] for r in rows) == sum(n for n, _ in truth.values())),
        ("total amount matches the source", sum(r[3] for r in rows) == sum(a for _, a in truth.values())),
        ("every day and segment matches the source", {r[:2]: r[2:] for r in rows} == truth and len(keys) == len(truth)),
        ("running the last night again changes nothing", gold(db) == rows),
    ])


def round_2(models):
    db, src, cursor = sqlite3.connect(":memory:"), Source(), ""
    db.executescript(SCHEMA)
    db.execute("INSERT INTO closed_months VALUES ('2026-11')")
    db.executemany("INSERT INTO gold_daily_sales VALUES (?,?,?,?)", PUBLISHED)
    for day in DAYS_2:
        happen_2(src, day)
        load(db, src, day, cursor, whole_list=day != DAYS_2[-1])        # the last night, the key query dies half way
        cursor = f"{day} 23:59"
        transform(db, models, day)

    def silver():
        return {pid for pid, in db.execute("SELECT id FROM silver_payments")}

    def after_close():
        return sorted(db.execute("SELECT id, day, amount FROM gold_after_close"))
    truth, rows, ids, late_rows = src.truth(), gold(db), silver(), after_close()
    published = {(d, s): (n, a) for d, s, n, a in PUBLISHED}
    want = {**{k: v for k, v in truth.items() if k[0] >= "2026-12"}, **published}
    late = sorted((pid, at[:10], amount) for pid, (_, amount, at, _) in src.payments.items() if at < "2026-12")
    compare(sorted({d for d, _ in want}), want, rows)

    transform(db, models, DAYS_2[-1])
    open_rows = [r for r in rows if r[0] >= "2026-12"]
    return report([
        ("the closed month is as it was published", [r for r in rows if r[0] < "2026-12"] == PUBLISHED),
        ("rows too late for the closed month are listed once", late_rows == late),
        ("half a key list deletes nothing that lives", {p for p, v in src.payments.items() if v[2] >= "2026-12"} <= ids),
        ("the payment deleted two nights ago stays deleted", 3 not in ids),
        ("every open day and segment matches the source",
         {r[:2]: r[2:] for r in open_rows} == {k: v for k, v in truth.items() if k[0] >= "2026-12"}
         and len(open_rows) == len({r[:2] for r in open_rows})),
        ("running the last night again changes nothing", (gold(db), silver(), after_close()) == (rows, ids, late_rows)),
    ])


def main():
    second = "--round 2" in " ".join(sys.argv[1:])
    folder = ("solution-round2" if second else "solution") if "--solution" in sys.argv else "models"
    print(f"models: {folder}/" + (" (round 2)" if second else "") + "\n")
    return (round_2 if second else round_1)(HERE / folder)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Check exercise.py. THIS FILE HOLDS THE ANSWER: write your own first.

python3 check.py              checks exercise.py
python3 check.py --solution   checks the answer below

Database and Transaction come from exercise.py; the checker adds the crashes.
"""
import importlib.util
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True


def solution(db, key, order, amount):
    with db.transaction() as tx:
        receipt = tx.lookup(key)
        if receipt is None:
            receipt = tx.charge(order, amount)
            tx.save(key, receipt)       # the key and the charge commit together
        return receipt


class Crash(BaseException):
    """The process dies; `except Exception` must not catch it."""


def load():
    path = Path(__file__).resolve().parent / "exercise.py"
    spec = importlib.util.spec_from_file_location("exercise", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def charged_once(handle, m):
    db = m.Database()
    got = handle(db, "k1", "order-1", 50)
    if len(db.charges) != 1:
        return f"one request for order-1: the card was charged {len(db.charges)} times, expected 1"
    if got != db.charges[0][0]:
        return f"one request for order-1: returned {got!r}, expected the receipt {db.charges[0][0]!r}"


def retry_does_not_charge(handle, m):
    db = m.Database()
    for _ in range(3):
        handle(db, "k1", "order-1", 50)
    if len(db.charges) != 1:
        return f"key k1 arrived 3 times: the card was charged {len(db.charges)} times, expected 1"


def retry_returns_first_result(handle, m):
    db = m.Database()
    first = handle(db, "k1", "order-1", 50)
    handle(db, "k2", "order-2", 70)
    again = handle(db, "k1", "order-1", 50)
    if again != first:
        return f"key k1 sent again: returned {again!r}, but the first arrival returned {first!r}"


def two_keys_two_payments(handle, m):
    db = m.Database()
    a = handle(db, "k1", "order-1", 50)
    b = handle(db, "k2", "order-1", 50)
    if len(db.charges) != 2:
        return (f"keys k1 and k2, both order-1 for 50: the card was charged {len(db.charges)} times, "
                f"expected 2")
    if a == b:
        return f"keys k1 and k2 both returned {a!r}, expected two different receipts"


def shuffled_retries(handle, m):
    db = m.Database()
    arrivals = [i for i in range(300) for _ in range(1 + i % 4)]
    random.Random(4).shuffle(arrivals)
    seen = {}
    for i in arrivals:
        got = handle(db, f"k{i}", f"order-{i % 20}", 10 + i % 3)
        if seen.setdefault(i, got) != got:
            return f"key k{i} returned {seen[i]!r} on one arrival and {got!r} on a later one"
    if len(db.charges) != 300:
        return f"300 keys in {len(arrivals)} shuffled arrivals: {len(db.charges)} charges, expected 300"


def crash_then_retry(handle, m):
    for nth in (1, 2, 3):
        for moment in ("before", "after"):
            class Crashing(m.Database):
                commits = 0

                def commit(self, tx):
                    self.commits += 1
                    if self.commits == nth and moment == "before":
                        raise Crash
                    super().commit(tx)
                    if self.commits == nth and moment == "after":
                        raise Crash

            db = Crashing()
            try:
                handle(db, "k1", "order-1", 50)
                continue                                  # it never reached that commit
            except Crash:
                pass
            got = handle(db, "k1", "order-1", 50)
            where = f"crash just {moment} commit {nth}, then one retry"
            if len(db.charges) != 1:
                return f"{where}: the card was charged {len(db.charges)} times, expected 1"
            if got != db.charges[0][0]:
                return f"{where}: the retry returned {got!r}, expected {db.charges[0][0]!r}"


CHECKS = [
    ("one request charges the card once and returns the receipt", charged_once),
    ("a retry does not charge again", retry_does_not_charge),
    ("a retry gets the same receipt as the first arrival", retry_returns_first_result),
    ("two keys with the same order and amount are two payments", two_keys_two_payments),
    ("many shuffled retries give one charge per key", shuffled_retries),
    ("a crash at any commit, then a retry, leaves exactly one charge", crash_then_retry),
]


def main():
    try:
        m = load()
    except Exception as e:
        print(f"exercise.py does not load: {type(e).__name__}: {e}")
        return 1
    if "--solution" in sys.argv[1:]:
        handle = solution
    else:
        handle = m.handle
        try:
            handle(m.Database(), "probe", "order-0", 1)
        except NotImplementedError:
            print("Nothing to check yet: write handle() in exercise.py, then run this again.")
            return 1
        except Exception:
            pass                                          # the checks report it
    passed = 0
    for name, check in CHECKS:
        try:
            problem = check(handle, m)
        except Exception as e:
            problem = f"your code raised {type(e).__name__}: {' '.join(str(e).split())}"
        print(f"[{'FAIL' if problem else 'pass'}] {name}")
        if problem:
            print(f"       {problem}")
        else:
            passed += 1
    print(f"\n{passed} of {len(CHECKS)} checks pass.")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())

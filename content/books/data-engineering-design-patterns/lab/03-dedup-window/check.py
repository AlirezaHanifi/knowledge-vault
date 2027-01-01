#!/usr/bin/env python3
"""Check exercise.py. THIS FILE HOLDS THE ANSWER: write your own first.

python3 check.py              checks exercise.py
python3 check.py --solution   checks the answer below
"""
import importlib.util
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True


class Solution:
    def __init__(self, window_s):
        self.window_s, self.seen = window_s, {}

    def accept(self, t, key):
        # keys are inserted in arrival order, so the oldest is always first
        while self.seen:
            oldest, first = next(iter(self.seen.items()))
            if t - first < self.window_s:
                break
            del self.seen[oldest]
        if key in self.seen:
            return False
        self.seen[key] = t
        return True


def replay(cls, window, records):
    """Feed (t, key, expected) records; return the first wrong decision."""
    d = cls(window)
    history = []
    for t, key, want in records:
        got = d.accept(t, key)
        history.append(f"{key}@{t}s")
        if bool(got) != want or got is None:
            return (f"window {window} s, records {', '.join(history)}: the last one returned {got}, "
                    f"expected {want}")


def first_and_retry(cls):
    return replay(cls, 10, [(0, "a", True), (1, "a", False)])


def retry_among_others(cls):
    return replay(cls, 10, [(0, "a", True), (1, "b", True), (2, "c", True), (9, "a", False), (9.5, "b", False)])


def new_after_window(cls):
    return replay(cls, 10, [(0, "a", True), (10, "a", True), (25, "a", True)])


def duplicate_keeps_the_clock(cls):
    return replay(cls, 10, [(0, "a", True), (6, "a", False), (12, "a", True)])


def state_stays_bounded(cls):
    d = cls(10)
    for t in list(range(100)) + [1000]:
        d.accept(t, f"k{t}")
        live = min(t + 1, 10) if t < 100 else 1
        if len(d.seen) != live:
            return (f"window 10 s, one new key per second: at t={t} s self.seen holds {len(d.seen)} keys, "
                    f"expected {live}")
        total = sum(len(v) for v in vars(d).values() if hasattr(v, "__len__") and not isinstance(v, str))
        if total > 3 * live + 2:
            return f"window 10 s: at t={t} s the object holds {total} entries for {live} remembered keys"


def lab_like_stream(cls):
    rng = random.Random(3)
    stream = []
    for i in range(5000):
        t = i / 64
        stream.append((t, f"e{i}"))
        if rng.random() < 0.2:
            delay = rng.expovariate(1 / 8) if rng.random() < 0.7 else rng.uniform(20, 70)
            stream.append((t + round(delay * 8) / 8, f"e{i}"))
    stream.sort()
    for window in (5, 30):
        mine, ref = cls(window), Solution(window)
        got = sum(bool(mine.accept(t, k)) for t, k in stream)
        want = sum(ref.accept(t, k) for t, k in stream)
        if got != want:
            return (f"{len(stream):,} records with retries, window {window} s: {got:,} passed downstream, "
                    f"expected {want:,}")


CHECKS = [
    ("the first record passes and its immediate retry is dropped", first_and_retry),
    ("a retry is still caught after other keys have arrived", retry_among_others),
    ("a key that returns after the window is new again", new_after_window),
    ("a dropped duplicate does not change how long a key is remembered", duplicate_keeps_the_clock),
    ("state holds only the keys still inside the window", state_stays_bounded),
    ("a long stream with retries passes the right number of records", lab_like_stream),
]


def load():
    path = Path(__file__).resolve().parent / "exercise.py"
    spec = importlib.util.spec_from_file_location("exercise", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    if "--solution" in sys.argv[1:]:
        cls = Solution
    else:
        try:
            cls = load().Deduplicator
            cls(10).accept(0, "probe")
        except NotImplementedError:
            print("Nothing to check yet: write Deduplicator.accept() in exercise.py, then run this again.")
            return 1
        except Exception as e:
            if "cls" not in locals():
                print(f"exercise.py does not load: {type(e).__name__}: {e}")
                return 1
    passed = 0
    for name, check in CHECKS:
        try:
            problem = check(cls)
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

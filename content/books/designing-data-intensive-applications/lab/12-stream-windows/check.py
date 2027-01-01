"""Checks exercise.py. This file gives the answer away (--solution uses windows.py): write yours first.

    python3 check.py              your count_events() from exercise.py
    python3 check.py --solution   the "drop" policy of windows.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import windows  # noqa: E402

UNWRITTEN = "exercise.py is not written yet: write count_events(), then run python3 check.py again."


def solution(events, grace):
    _, counts, dropped, _ = windows.run(events, grace, "drop")
    return {w * windows.WINDOW: n for w, n in counts.items()}, dropped


def call(count_events, events, grace):
    out = count_events(list(events), grace)
    assert isinstance(out, tuple) and len(out) == 2, f"count_events() returned {out!r}, expected (counts, dropped)"
    counts, dropped = out
    return {start: n for start, n in counts.items() if n}, dropped


def expect(count_events, events, want, story, grace=5):
    got = call(count_events, events, grace)
    assert got == want, (f"{story}: (event_time, arrival) {events} with grace {grace} gave "
                         f"(counts, dropped) = {got}, expected {want}")


def on_time(count_events):
    expect(count_events, [(10, 11), (20, 22), (70, 71)], ({0: 2, 60: 1}, 0), "three events that arrive at once")


def delayed(count_events):
    expect(count_events, [(50, 63)], ({0: 1}, 0), "an event of the first minute arrives in the second")


def boundary(count_events):
    expect(count_events, [(59.5, 59.6), (60, 60.1), (120, 120.1)], ({0: 1, 60: 1, 120: 1}, 0),
           "events on and next to a window boundary")


def out_of_order(count_events):
    expect(count_events, [(61, 61.5), (59, 62)], ({0: 1, 60: 1}, 0), "an older event arrives after a newer one")


def closing(count_events):
    expect(count_events, [(50, 64.5)], ({0: 1}, 0), "just before the window closes")
    expect(count_events, [(50, 65)], ({}, 1), "exactly when the window closes")
    expect(count_events, [(50, 200)], ({}, 1), "long after the window closed")
    expect(count_events, [(50, 80)], ({0: 1}, 0), "a longer grace period", grace=60)


def every_drop_counted(count_events):
    events = windows.make_stream()
    counts, dropped = call(count_events, events, 5)
    total = sum(counts.values()) + dropped
    assert total == len(events), (f"windows.py stream: {len(events)} events went in, but counted "
                                  f"{sum(counts.values())} plus dropped {dropped} is {total}")


def same_as_the_lab(count_events):
    for seed, grace in ((4, 5), (4, 60), (9, 0), (11, 5)):
        events = windows.make_stream(seed)
        counts, dropped = call(count_events, events, grace)
        want_counts, want_dropped = call(solution, events, grace)
        where = f"stream seed {seed}, grace {grace}:"
        for start in sorted(set(counts) | set(want_counts)):
            assert counts.get(start, 0) == want_counts.get(start, 0), (
                f"{where} window {start} holds {counts.get(start, 0)} events, expected {want_counts.get(start, 0)}")
        assert dropped == want_dropped, f"{where} dropped {dropped}, expected {want_dropped}"


CHECKS = [
    ("events that arrive at once are counted", on_time),
    ("a delayed event is counted in the minute it happened", delayed),
    ("an event on a boundary belongs to exactly one window", boundary),
    ("an out-of-order event is accepted while its window is open", out_of_order),
    ("a window closes when the watermark reaches its end", closing),
    ("every event is either counted or counted as dropped", every_drop_counted),
    ("four streams give the same numbers as the lab", same_as_the_lab),
]


def load(name: str, functions: list, probes: list):
    """The reader's functions from exercise.py next to this script, or None while they are unwritten."""
    try:
        sys.path.insert(0, str(HERE))
        module = __import__(name)
        found = [getattr(module, f) for f in functions]
    except Exception as e:
        print(f"{name}.py could not be loaded: {type(e).__name__}: {e}")
        return None
    unwritten = 0
    for function, args in zip(found, probes):
        try:
            function(*args)
        except NotImplementedError:
            unwritten += 1
        except Exception:
            pass                                     # reported by the checks
    if unwritten == len(found):
        print(UNWRITTEN)
        return None
    return found


def report(checks, functions) -> int:
    passed = 0
    for name, check in checks:
        try:
            check(*functions)
        except AssertionError as e:
            problem = str(e)
        except NotImplementedError:
            problem = "a function this check needs is not written yet"
        except Exception as e:
            problem = f"your code raised {type(e).__name__}: {e}"
        else:
            passed += 1
            print(f"[pass] {name}")
            continue
        print(f"[FAIL] {name}\n       {problem}")
    print(f"\n{passed} of {len(checks)} checks pass.")
    return 0 if passed == len(checks) else 1


def main() -> int:
    if "--solution" in sys.argv[1:]:
        return report(CHECKS, [solution])
    functions = load("exercise", ["count_events"], [([(1, 2)], 5)])
    return 1 if functions is None else report(CHECKS, functions)


if __name__ == "__main__":
    sys.exit(main())

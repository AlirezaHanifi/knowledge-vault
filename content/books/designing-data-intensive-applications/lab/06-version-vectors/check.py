"""Checks exercise.py. This file gives the answer away (--solution uses cart.py): write yours first.

    python3 check.py              your compare() and store() from exercise.py
    python3 check.py --solution   the rule as cart.py implements it
"""

from __future__ import annotations

import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
UNWRITTEN = "exercise.py is not written yet: write compare() and store(), then run python3 check.py again."


def solution():
    sys.path.insert(0, str(HERE))
    import cart

    def store(siblings, vector, value):
        replica = cart.Replica("-")
        replica.siblings = list(siblings)
        replica.receive(vector, value)
        return replica.siblings

    return [cart.compare, store]


def apply(store, writes):
    """Deliver writes to one empty replica, in order."""
    siblings = []
    for vector, value in writes:
        out = store([(dict(v), s) for v, s in siblings], dict(vector), value)
        assert isinstance(out, list), f"store() returned {type(out).__name__}, expected the new list of siblings"
        siblings = out
    return siblings


def canonical(siblings):
    return sorted((sorted(v.items()), value) for v, value in siblings)


def expect(store, writes, want, story):
    got = apply(store, writes)
    assert canonical(got) == canonical(want), (f"{story}: writes {writes} left {[s for _, s in got]}, "
                                               f"expected {[s for _, s in want]}")


def expect_compare(compare, cases):
    for a, b, want in cases:
        got = compare(dict(a), dict(b))
        assert got == want, f"compare({a}, {b}) returned {got!r}, expected {want!r}"


def ordered_vectors(compare, store):
    expect_compare(compare, [
        ({"A": 1}, {"A": 2}, "happens-before"),
        ({"A": 2}, {"A": 1}, "happens-after"),
        ({"A": 1}, {"A": 1, "B": 1}, "happens-before"),
        ({"A": 1, "B": 1}, {"B": 1}, "happens-after"),
    ])


def equal_and_concurrent(compare, store):
    expect_compare(compare, [
        ({"A": 1}, {"A": 1}, "equal"),
        ({}, {}, "equal"),
        ({"A": 1}, {"B": 1}, "concurrent"),
        ({"A": 2}, {"A": 1, "B": 1}, "concurrent"),
    ])


def seen_value_replaced(compare, store):
    old, new = ({"A": 1}, "milk"), ({"A": 2}, "milk+eggs")
    expect(store, [old, new], [new], "the second writer had read the first value")


def concurrent_values_kept(compare, store):
    a, b = ({"A": 1}, "milk"), ({"B": 1}, "eggs")
    expect(store, [a, b], [a, b], "neither writer had seen the other")


def only_seen_siblings_replaced(compare, store):
    a, b = ({"A": 1}, "milk"), ({"B": 1}, "eggs")
    c = ({"A": 2}, "milk+flour")
    expect(store, [a, b, c], [b, c], "the third writer had seen milk but not eggs")
    merged = ({"A": 3, "B": 1}, "all")
    expect(store, [a, b, c, merged], [merged], "the last writer had seen every sibling")


def repeats_and_latecomers(compare, store):
    a, b, new = ({"A": 1}, "milk"), ({"B": 1}, "eggs"), ({"A": 2}, "milk+flour")
    expect(store, [a, a], [a], "the network delivered one write twice")
    expect(store, [new, a], [new], "an outdated write arrived late")
    expect(store, [new, b, a], [new, b], "an outdated write arrived late next to two siblings")


def random_deliveries(compare, store):
    rng = random.Random(6)

    def built_on(x, y):                              # the writer of y had seen x
        return x != y and all(y.get(k, 0) >= n for k, n in x.items())

    for trial in range(200):
        writes, inbox, held = [], {r: [] for r in "ABC"}, {r: [] for r in "ABC"}
        for step in range(14):
            name = rng.choice("ABC")
            if not writes or rng.random() < 0.45:    # a client writes at this replica
                known = [v for v, _ in inbox[name]]
                context = {k: max(v.get(k, 0) for v in known) for v in known for k in v}
                vector = dict(context)
                vector[name] = context.get(name, 0) + 1
                writes.append((vector, f"w{step}"))
                write = writes[-1]
            else:                                    # replication: any earlier write, maybe again
                write = rng.choice(writes)
            inbox[name].append(write)
            out = store([(dict(v), s) for v, s in held[name]], dict(write[0]), write[1])
            held[name] = out
            want = []
            for w in inbox[name]:
                if w not in want and not any(built_on(w[0], other[0]) for other in inbox[name]):
                    want.append(w)
            assert canonical(out) == canonical(want), (
                f"random case {trial}: replica {name} received {inbox[name]} and holds "
                f"{[s for _, s in out]}, expected {[s for _, s in want]}")


CHECKS = [
    ("ordered vectors are told apart", ordered_vectors),
    ("equal and concurrent vectors are told apart", equal_and_concurrent),
    ("a value the writer had seen is replaced", seen_value_replaced),
    ("two writes that did not see each other are both kept", concurrent_values_kept),
    ("a write replaces only the siblings it had seen", only_seen_siblings_replaced),
    ("a repeated or outdated write changes nothing", repeats_and_latecomers),
    ("200 random delivery orders keep the right siblings", random_deliveries),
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
        return report(CHECKS, solution())
    functions = load("exercise", ["compare", "store"], [({}, {}), ([], {"A": 1}, "x")])
    return 1 if functions is None else report(CHECKS, functions)


if __name__ == "__main__":
    sys.exit(main())

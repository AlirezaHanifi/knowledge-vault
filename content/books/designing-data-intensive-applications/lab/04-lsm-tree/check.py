"""Checks exercise.py. This file holds the answer (solution() below): write yours first.

    python3 check.py              your compact() from exercise.py
    python3 check.py --solution   the answer below
"""

from __future__ import annotations

import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
UNWRITTEN = "exercise.py is not written yet: write compact(), then run python3 check.py again."


def solution(segments, includes_oldest):
    newest = {}
    for segment in segments:                         # newest first: the first one seen wins
        for key, value in segment:
            newest.setdefault(key, value)
    return [(k, v) for k, v in sorted(newest.items()) if not (v is None and includes_oldest)]


def merge(compact, segments, includes_oldest):
    out = compact([list(s) for s in segments], includes_oldest)
    assert isinstance(out, list), f"compact() returned {type(out).__name__}, expected a list of (key, value) pairs"
    return [tuple(record) for record in out]


def read(segments, key):
    """What the tree answers for a key: the first segment that holds it decides."""
    for segment in segments:
        for k, value in segment:
            if k == key:
                return value
    return None


def all_keys_arrive(compact):
    segments = [[("b", "2"), ("d", "4")], [("a", "1"), ("c", "3")]]
    out = merge(compact, segments, True)
    want = [("a", "1"), ("b", "2"), ("c", "3"), ("d", "4")]
    assert sorted(out) == want, f"merging {segments} gave {out}, expected the four records {want}"


def sorted_and_unique(compact):
    segments = [[("b", "2"), ("e", "5")], [("a", "1"), ("b", "0"), ("f", "6")], [("c", "3")]]
    out = merge(compact, segments, True)
    keys = [k for k, _ in out]
    assert keys == sorted(set(keys)), f"merging {segments} gave keys {keys}, expected each key once in ascending order"


def newest_wins(compact):
    segments = [[("k", "apple")], [("k", "zebra")], [("k", "mango")]]
    out = merge(compact, segments, True)
    assert out == [("k", "apple")], f"newest-first segments {segments} gave {out}, expected [('k', 'apple')]"


def deleted_stays_deleted(compact):
    segments = [[("k", None)], [("k", "old"), ("x", "1")]]
    out = merge(compact, segments, True)
    assert read([out], "k") is None, f"k was deleted in the newer of {segments}, but reading the result gives {read([out], 'k')!r}"
    assert read([out], "x") == "1", f"x was never deleted in {segments}, but reading the result gives {read([out], 'x')!r}"


def no_useless_tombstones(compact):
    segments = [[("a", None), ("b", "2")], [("c", None)]]
    out = merge(compact, segments, True)
    assert out == [("b", "2")], (f"merging {segments}, with nothing older on disk, gave {out}, "
                                 f"expected [('b', '2')]")


def no_return_from_the_dead(compact):
    merged = [[("k", None)], [("k", "v2")]]
    older = [[("k", "v1")]]
    out = merge(compact, merged, False)
    got = read([out, *older], "k")
    assert got is None, (f"merged {merged} with older segment {older[0]} left on disk: result {out}, "
                         f"then reading k gives {got!r}, expected nothing (it was deleted)")


def random_histories(compact):
    rng = random.Random(4)
    keys = [f"k{i:02d}" for i in range(12)]
    for trial in range(300):
        tree = []
        for _ in range(rng.randint(2, 6)):
            chosen = sorted(rng.sample(keys, rng.randint(1, 7)))
            tree.append([(k, None if rng.random() < 0.3 else f"v{rng.randint(0, 99)}") for k in chosen])
        n = rng.randint(2, len(tree))
        oldest = n == len(tree)
        out = merge(compact, tree[:n], oldest)
        where = f"random case {trial}, merging {tree[:n]}:"
        assert out == sorted(out, key=lambda r: r[0]) and len(dict(out)) == len(out), f"{where} keys out of order or repeated in {out}"
        assert not (oldest and any(v is None for _, v in out)), f"{where} nothing is older, yet {out} still holds a deletion"
        for k in keys:
            before, after = read(tree, k), read([out, *tree[n:]], k)
            assert before == after, f"{where} {k} read {before!r} before compaction and {after!r} after"


CHECKS = [
    ("every key of the inputs reaches the result", all_keys_arrive),
    ("the result is sorted, each key once", sorted_and_unique),
    ("the newest value of a key wins", newest_wins),
    ("a deleted key stays deleted", deleted_stays_deleted),
    ("no tombstone is left when nothing older exists", no_useless_tombstones),
    ("a deleted key does not come back from an older segment", no_return_from_the_dead),
    ("300 random trees read the same before and after", random_histories),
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
    functions = load("exercise", ["compact"], [([[("a", "1")]], True)])
    return 1 if functions is None else report(CHECKS, functions)


if __name__ == "__main__":
    sys.exit(main())

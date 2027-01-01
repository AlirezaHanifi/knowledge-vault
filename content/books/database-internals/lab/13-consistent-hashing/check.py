#!/usr/bin/env python3
"""Check exercise.py. THIS FILE HOLDS THE ANSWER: write your own first.

python3 check.py              checks exercise.py
python3 check.py --solution   checks the answer below
"""
import bisect
import hashlib
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
KEYS = [f"key-{i}" for i in range(20_000)]
NAMES = [f"node-{i}" for i in range(10)]


def point(s):
    return int.from_bytes(hashlib.md5(s.encode()).digest()[:8], "big")


class Solution:
    def __init__(self, vnodes=100):
        self.vnodes, self.points = vnodes, []

    def add_node(self, name):
        for i in range(self.vnodes):
            bisect.insort(self.points, (point(f"{name}#{i}"), name))

    def owner(self, key):
        i = bisect.bisect_left(self.points, (point(key),))
        return self.points[i % len(self.points)][1]     # past the last point: the first


def build(cls, names, vnodes):
    ring = cls(vnodes)
    for name in names:
        ring.add_node(name)
    return ring


def compare(cls, names, vnodes, keys):
    mine, ref = build(cls, names, vnodes), build(Solution, names, vnodes)
    for key in keys:
        got, want = mine.owner(key), ref.owner(key)
        if got != want:
            return (f"{len(names)} nodes, {vnodes} position(s) each: owner({key!r}) is {got!r}, "
                    f"expected {want!r}")


def last_point(names, vnodes):
    return max(point(f"{n}#{i}") for n in names for i in range(vnodes))


def one_node(cls):
    end = last_point(["node-0"], 1)
    return compare(cls, ["node-0"], 1, [k for k in KEYS if point(k) <= end][:200])


def next_position(cls):
    names = NAMES[:4]
    end = last_point(names, 1)
    return compare(cls, names, 1, [k for k in KEYS if point(k) <= end][:2000])


def past_the_end(cls):
    names = NAMES[:4]
    end = last_point(names, 1)
    return compare(cls, names, 1, [k for k in KEYS if point(k) > end][:200])


def every_position_counts(cls):
    ring = build(cls, NAMES, 100)
    loads = {n: 0 for n in NAMES}
    for key in KEYS:
        owner = ring.owner(key)
        if owner not in loads:
            return f"10 nodes: owner({key!r}) is {owner!r}, which is not the name of a node"
        loads[owner] += 1
    peak = max(loads.values()) / (len(KEYS) / len(NAMES))
    if peak > 1.4:
        return (f"10 nodes, 100 positions each: the busiest node holds {peak:.2f} times the mean load, "
                f"expected under 1.4")
    return compare(cls, NAMES, 100, KEYS[:5000])


def adding_moves_little(cls):
    ring = build(cls, NAMES, 100)
    before = [ring.owner(k) for k in KEYS]
    ring.add_node("node-new")
    after = [ring.owner(k) for k in KEYS]
    moved = [(a, b) for a, b in zip(before, after) if a != b]
    wrong = sum(b != "node-new" for _, b in moved)
    if wrong:
        return (f"an 11th node joins: {wrong:,} of {len(KEYS):,} keys moved from one old node to another, "
                f"expected 0")
    share = len(moved) / len(KEYS)
    if not 0.05 < share < 0.14:
        return f"an 11th node joins: it took {share:.1%} of the keys, expected about {1 / 11:.1%}"


# Run in a fresh interpreter, so that each process has its own hash seed.
PROBE = """
import importlib.util, sys
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("m", sys.argv[1])
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
ring = getattr(m, sys.argv[2])(20)
for i in range(5):
    ring.add_node(f"node-{i}")
print(",".join(ring.owner(f"key-{i}") for i in range(200)))
"""


def same_in_every_process(cls):
    path, name = (__file__, "Solution") if cls is Solution else (HERE / "exercise.py", "Ring")
    answers = []
    for seed in ("1", "2"):
        run = subprocess.run([sys.executable, "-B", "-c", PROBE, str(path), name], capture_output=True,
                             text=True, timeout=10, env={**os.environ, "PYTHONHASHSEED": seed})
        if run.returncode:
            return f"your code failed in a new process: {run.stderr.strip().splitlines()[-1]}"
        answers.append(run.stdout.strip().split(","))
    differ = [i for i, (a, b) in enumerate(zip(*answers)) if a != b]
    if differ:
        i = differ[0]
        return (f"two processes, same nodes: owner('key-{i}') is {answers[0][i]!r} in one and "
                f"{answers[1][i]!r} in the other ({len(differ)} of 200 keys differ)")


CHECKS = [
    ("with one node, a key before its position goes to it", one_node),
    ("a key goes to the node at the next position", next_position),
    ("a key past the largest position still has the right owner", past_the_end),
    ("all positions of a node take keys", every_position_counts),
    ("a new node takes keys and no other key moves", adding_moves_little),
    ("two processes agree on every owner", same_in_every_process),
]


def load():
    spec = importlib.util.spec_from_file_location("exercise", HERE / "exercise.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    if "--solution" in sys.argv[1:]:
        cls = Solution
    else:
        try:
            cls = load().Ring
        except Exception as e:
            print(f"exercise.py does not load: {type(e).__name__}: {e}")
            return 1
        try:
            build(cls, ["node-0"], 1).owner("probe")
        except NotImplementedError:
            print("Nothing to check yet: write Ring.add_node() and Ring.owner() in exercise.py, "
                  "then run this again.")
            return 1
        except Exception:
            pass                                          # the checks report it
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

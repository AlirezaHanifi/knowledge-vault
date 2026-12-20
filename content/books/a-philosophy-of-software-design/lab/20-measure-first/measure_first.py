"""Count operations, not time: a Buffer's common path before and after a redesign.

Both classes do the same job: append `n` bytes to a buffer made of chunks.
`Original` mimics the layered code of Figure 20.2 and `Redesigned` the single
test of Figure 20.3. Every conditional test counts as one check and every
extra method call counts as one call. The workload is seeded, so the output is
the same on every run.
"""
import random
from collections import Counter

ALLOC = 64            # bytes in one allocation
OPS = 10_000          # appends in the workload
SEED = 20


class Original:
    """Layered code: alloc -> allocate_append -> Allocation.allocate_append."""

    def __init__(self, stats):
        self.stats = stats
        self.chunks = []          # (internal?, length)
        self.free = 0             # unused bytes after the newest allocation; None before the first
        self.has_alloc = False
        self.last_adjacent = False

    def _alloc_try(self, n):                       # Allocation::allocateAppend
        self.stats["calls"] += 1
        self.stats["checks"] += 1                  # enough room?
        if self.free < n:
            return False
        self.free -= n
        return True

    def _allocate_append(self, n):                 # Buffer::allocateAppend
        self.stats["calls"] += 1
        self.stats["checks"] += 1                  # any allocations at all?
        if self.has_alloc:
            ok = self._alloc_try(n)
            self.stats["checks"] += 1              # result tested again
            if ok:
                return True
        self.has_alloc = True
        self.free = ALLOC - n                      # new allocation, always fits
        return False

    def append_external(self, n):
        self.chunks.append((False, n))
        self.free = 0             # the space after it is no longer adjacent to the last chunk

    def alloc(self, n, internal=True):             # Buffer::alloc
        before = dict(self.stats)
        in_place = self._allocate_append(n)
        self.stats["checks"] += 1                  # is there a last chunk?
        last = self.chunks[-1] if self.chunks else None
        grown = False
        if last is not None:
            self.stats["checks"] += 1              # is it internal?
            if last[0]:
                self.stats["checks"] += 1          # is the new space adjacent?
                if in_place:
                    self.chunks[-1] = (True, last[1] + n)
                    grown = True
        if not grown:
            self.chunks.append((internal, n))
        return grown, {k: self.stats[k] - before[k] for k in self.stats}


class Redesigned:
    """One test on `available` rules out every special case."""

    def __init__(self, stats):
        self.stats = stats
        self.chunks = []
        self.available = 0   # free bytes right after the last chunk; 0 if it is external or absent

    def append_external(self, n):
        self.chunks.append((False, n))
        self.available = 0

    def alloc(self, n, internal=True):
        before = dict(self.stats)
        self.stats["checks"] += 1
        if self.available >= n:                    # the single test
            c = self.chunks[-1]
            self.chunks[-1] = (True, c[1] + n)
            self.available -= n
            grown = True
        else:                                      # off the critical path
            self.chunks.append((internal, n))
            self.available = (ALLOC - n) if internal else 0
            grown = False
        return grown, {k: self.stats[k] - before[k] for k in self.stats}


def workload():
    rng = random.Random(SEED)
    for _ in range(OPS):
        r = rng.random()
        if r < 0.90:
            yield rng.randint(1, 4), True          # small header-like append
        elif r < 0.97:
            yield 200, False                       # big external chunk
        else:
            yield 48, True                         # bigger append, may not fit


def run(cls):
    stats = Counter(checks=0, calls=0)
    buf = cls(stats)
    paths = {"fast": Counter(), "slow": Counter(), "external": Counter()}
    for n, internal in workload():
        if not internal:
            buf.append_external(n)
            paths["external"]["n"] += 1
            continue
        grown, delta = buf.alloc(n, internal)
        p = "fast" if grown else "slow"
        paths[p]["n"] += 1
        paths[p]["checks"] += delta["checks"]
        paths[p]["calls"] += delta["calls"]
    return paths


def main():
    print(f"{OPS:,} operations, seed {SEED}; external chunks do not go through alloc;")
    print("counts are checks (conditional tests) and extra method calls per alloc call\n")
    print(f"{'code':<12}{'path':<6}{'allocs':>9}{'share':>8}{'checks/op':>11}{'calls/op':>10}")
    totals = {}
    for name, cls in (("original", Original), ("redesigned", Redesigned)):
        paths = run(cls)
        tot = paths["fast"]["n"] + paths["slow"]["n"]  # calls to alloc; external chunks bypass it
        work = 0
        for p in ("fast", "slow"):
            d = paths[p]
            work += d["checks"] + d["calls"]
            print(f"{name:<12}{p:<6}{d['n']:>9,}{d['n'] / tot:>8.1%}"
                  f"{d['checks'] / d['n']:>11.2f}{d['calls'] / d['n']:>10.2f}")
        totals[name] = work
    print(f"\ntotal operations: original {totals['original']:,}, "
          f"redesigned {totals['redesigned']:,} "
          f"({totals['original'] / totals['redesigned']:.1f}x fewer)")


if __name__ == "__main__":
    main()

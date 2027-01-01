"""Exercise: write the Windowed Deduplicator's decision for one record.

Write Deduplicator.accept(). It is called once per record, in arrival order, and
returns True to pass the record downstream or False to drop it as a duplicate.

Rules:
- A record passes if its key is not remembered at that moment.
- A passed record's key is remembered for window_s seconds, counted from that
  record's arrival. A record arriving window_s or more later is new again.
- A dropped duplicate changes nothing about how long its key is remembered.
- State must stay bounded: after each call, self.seen has exactly one entry for
  every key still remembered at time t, and none for any other key. Anything
  else you keep must stay bounded in the same way.

The book: Data Engineering Design Patterns, Chapter 3, "Pattern: Windowed
Deduplicator" (pp. 46-50).

Check it with: python3 check.py
"""


class Deduplicator:
    def __init__(self, window_s: float):
        self.window_s = window_s
        self.seen = {}          # one entry per remembered key; the value is yours

    def accept(self, t: float, key: str) -> bool:
        """t is the arrival time in seconds and never decreases between calls."""
        raise NotImplementedError("write this")

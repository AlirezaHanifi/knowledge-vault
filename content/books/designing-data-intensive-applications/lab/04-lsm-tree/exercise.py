"""Your turn: write compaction, the merge of sorted segments into one.

DDIA 2nd ed., Chapter 4, "Log-Structured Storage": merging segments and
tombstones, p. 121 (Figure 4-3).

compact(segments, includes_oldest) gets some neighbouring segments of an
LSM-tree and returns the one segment that replaces them.

- A segment is a list of (key, value) pairs, sorted by key, each key once.
- `segments` is ordered newest first: segments[0] was written last.
- A value of None is a tombstone: the key was deleted at that point.
- includes_oldest is True when the last segment given is the oldest one on
  disk. When it is False, older segments exist that are not part of this merge.

The result is a segment too, and after it replaces its inputs every read of the
whole tree must answer as before. A record that can no longer affect any read
should not be kept. Loading everything into memory is fine here.

Check your work with:  python3 check.py
"""

from __future__ import annotations

Segment = list[tuple[str, "str | None"]]


def compact(segments: list[Segment], includes_oldest: bool) -> Segment:
    raise NotImplementedError("write this")

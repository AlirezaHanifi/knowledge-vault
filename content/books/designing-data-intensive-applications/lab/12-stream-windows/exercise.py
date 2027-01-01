"""Your turn: count events into one-minute windows and handle the late ones.

DDIA 2nd ed., Chapter 12, "Reasoning About Time", pp. 518-523: event time and
processing time, late events (pp. 520-521), tumbling windows (p. 522).

count_events(events, grace) gets (event_time, arrival) pairs in the order they
reach the consumer, both in seconds from the start of the stream.

- event_time is when it happened; arrival is the consumer's clock when it sees it.
- Windows are tumbling, WINDOW seconds long, named by their first second:
  0, 60, 120, ...  A window is about when things happened.
- The consumer's watermark is the one windows.py uses: its clock minus `grace`.
  A window closes the moment the watermark reaches the window's end. An event
  that arrives for a closed window (at that moment or after) is late.
- A late event is left out of the counts, but it must be counted as dropped, so
  that it can be monitored.

Return (counts, dropped): counts maps a window's first second to the number of
events counted in it; dropped is the number of late events.

Check your work with:  python3 check.py
"""

from __future__ import annotations

WINDOW = 60


def count_events(events: list[tuple[float, float]], grace: float) -> tuple[dict[int, int], int]:
    raise NotImplementedError("write this")

#!/usr/bin/env python3
"""Turn a diminishing-returns curve into a decision about the next experiment."""

import math

START = 0.3
CURRENT_CAP = 9.0
NEW_CAP = 14.0
SCALE = 12.16


def conversion(day, cap=CURRENT_CAP):
    return cap - (cap - START) * math.exp(-(day - 1) / SCALE)


def crossing_day(target, cap=CURRENT_CAP):
    if target >= cap:
        return None
    if target <= START:
        return 1
    return 1 - SCALE * math.log((cap - target) / (cap - START))


def main():
    print("Book anchors and vault curve (pp. 347-349)")
    print(f"  day 1: {conversion(1):.2f}% (book: about 0.3%)")
    print(f"  day 30: {conversion(30):.2f}% (book: 8.2% from 1,462 visitors)")
    print(f"  estimated current-strategy cap: {CURRENT_CAP:.1f}%")
    print("  intermediate points are a vault model, not the book's raw observations")

    print("\nDiminishing seven-day gains")
    for first, last in ((1, 7), (8, 14), (15, 21), (22, 28)):
        gain = conversion(last) - conversion(first)
        print(f"  days {first:2d}-{last:2d}: +{gain:.3f} percentage points")

    print("\nDecision at day 30")
    for target in (7.0, 10.0):
        crossing = crossing_day(target)
        if conversion(30) >= target:
            decision = "move to the next bottleneck; the target is already met"
        elif crossing is None:
            decision = f"change strategy; target exceeds the {CURRENT_CAP:.1f}% cap"
        else:
            decision = f"continue only if the expected gain beats its opportunity cost; crossing day {math.ceil(crossing)}"
        print(f"  target {target:.1f}%: {decision}")

    new_crossing = crossing_day(10.0, NEW_CAP)
    print("\nHypothetical new strategy (vault scenario, not a forecast)")
    print(f"  assumed cap: {NEW_CAP:.1f}%")
    print(f"  model crossing day for 10.0%: {math.ceil(new_crossing)}")
    print(f"  model day 30 conversion: {conversion(30, NEW_CAP):.2f}%")
    print("  required action: run fresh experiments and inspect the new acquisition cohort")


if __name__ == "__main__":
    main()

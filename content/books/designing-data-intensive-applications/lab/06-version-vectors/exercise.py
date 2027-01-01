"""Your turn: write the rule a replica applies to every write it gets.

DDIA 2nd ed., Chapter 6, "Detecting Concurrent Writes": happens-before,
pp. 238-239; capturing it, pp. 239-242; version vectors, p. 242.

A version vector is a dict from replica name to counter; a replica that is
missing from it counts as 0. A sibling is a (vector, value) pair.

compare(a, b) returns one of "equal", "happens-before" (a happened before b),
"happens-after" or "concurrent".

store(siblings, vector, value) returns the new list of siblings after a write
arrives, from a client or from another replica. The list must hold exactly the
writes that no other write received so far has built on. A value the writer had
already seen must not survive; a value it had not seen must not be lost; and
the network may deliver a write twice or very late. Order in the list is free.

The Replica class below is given and uses your two functions.

Check your work with:  python3 check.py
"""

from __future__ import annotations

Vector = dict[str, int]


def compare(a: Vector, b: Vector) -> str:
    raise NotImplementedError("write this")


def store(siblings: list[tuple[Vector, str]], vector: Vector, value: str) -> list[tuple[Vector, str]]:
    raise NotImplementedError("write this")


class Replica:
    def __init__(self, name: str):
        self.name = name
        self.siblings: list[tuple[Vector, str]] = []

    def context(self) -> Vector:
        """What a client gets with a read and sends back with its next write."""
        merged: Vector = {}
        for vector, _ in self.siblings:
            for replica, n in vector.items():
                merged[replica] = max(merged.get(replica, 0), n)
        return merged

    def write(self, value: str, context: Vector) -> Vector:
        vector = dict(context)
        vector[self.name] = max(self.context().get(self.name, 0), context.get(self.name, 0)) + 1
        self.receive(vector, value)
        return vector

    def receive(self, vector: Vector, value: str) -> None:
        self.siblings = store(self.siblings, vector, value)

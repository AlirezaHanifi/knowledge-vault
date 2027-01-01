"""Exercise: write a consistent hashing ring.

Write Ring.add_node() and Ring.owner().

Rules:
- The ring is the range of numbers that point() returns. It has no end: after
  the largest position comes the smallest one.
- A node sits at every position in positions(name, self.vnodes). Each of them
  is a place of its own on the ring.
- A key belongs to the node at the first position at or after point(key).
- Adding a node must leave every other key with its old owner.
- Every process, today or after a restart, must give the same answers.

The book: Database Internals, Chapter 13, "Database Partitioning" and
"Consistent Hashing" (pp. 270-271). Several positions per node (virtual nodes)
are the vault's addition.

Check it with: python3 check.py
"""
import hashlib


def point(s: str) -> int:
    """Where a string falls on the ring."""
    return int.from_bytes(hashlib.md5(s.encode()).digest()[:8], "big")


def positions(name: str, vnodes: int) -> list[int]:
    """The places a node takes on the ring."""
    return [point(f"{name}#{i}") for i in range(vnodes)]


class Ring:
    def __init__(self, vnodes: int = 100):
        self.vnodes = vnodes
        self.points = []        # yours to fill and to shape

    def add_node(self, name: str) -> None:
        raise NotImplementedError("write this")

    def owner(self, key: str) -> str:
        """The name of the node that holds this key; at least one node exists."""
        raise NotImplementedError("write this")

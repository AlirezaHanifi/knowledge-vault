"""Exercise: write the payment receiver so that retries are safe.

Write handle(). The sender gives every payment a fresh key and sends the same key
again on every retry, until it sees a response.

Rules:
- One key means one charge, however many times the request arrives.
- Every arrival of a key returns the same receipt: the one from its charge.
- Two keys are two payments, even when order and amount are equal.
- The process may crash at any moment. The sender then retries; afterwards the
  card must have been charged exactly once for that key.
- Touch the database only through db.transaction().

The book: Think Distributed Systems, Chapter 4, "Idempotence" and "Exactly-once
processing semantics" (pp. 60-65).

Check it with: python3 check.py
"""
from contextlib import contextmanager


class Transaction:
    """Writes become durable together when the `with` block ends, or not at all."""

    def __init__(self, db):
        self.db, self.charges, self.results = db, [], {}

    def lookup(self, key):
        """The result saved under this key, or None."""
        return self.results.get(key, self.db.results.get(key))

    def charge(self, order, amount):
        """Charge the card and return the receipt."""
        receipt = f"receipt-{len(self.db.charges) + len(self.charges) + 1}"
        self.charges.append((receipt, order, amount))
        return receipt

    def save(self, key, result):
        self.results[key] = result


class Database:
    def __init__(self):
        self.charges, self.results = [], {}

    @contextmanager
    def transaction(self):
        tx = Transaction(self)
        yield tx                # an exception or a crash inside discards the writes
        self.commit(tx)

    def commit(self, tx):
        self.charges += tx.charges
        self.results.update(tx.results)


def handle(db: Database, key: str, order: str, amount: int) -> str:
    """Process one arrival of a payment request and return its receipt."""
    raise NotImplementedError("write this")

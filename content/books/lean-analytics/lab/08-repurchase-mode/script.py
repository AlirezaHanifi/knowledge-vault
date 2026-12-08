"""Which e-commerce mode? Repurchase rates from an order log (Lean Analytics, pp. 72-74).

Three made-up stores sell to customers with different buying habits. The script
generates two years of orders for each (seeded, so every run is identical),
then computes the two rates the book uses to place a store in acquisition,
hybrid or loyalty mode:

  annual repurchase rate  = share of last year's buyers who buy again this year
  90-day repurchase rate  = share of new buyers who buy again within 90 days

It also computes a look-alike that is not the book's metric — the share of this
year's buyers who also bought last year — to show how a different denominator
moves the number. Standard library only; nothing is written to disk.
"""
import random

DAYS = 365
STORES = [
    # name, mean purchases per customer per year, new customers per year
    ("Dive gear", 0.45, 4000),
    ("Shoes", 1.00, 4000),
    ("Everyday goods", 3.20, 4000),
]


def orders_for(rate_per_year, new_per_year, seed):
    """Return {customer: sorted purchase days} over two years (days 0..729)."""
    rng = random.Random(seed)
    log = {}
    cid = 0
    for year in (0, 1):
        # Year two acquires 50% more customers than year one: a growing store.
        n = new_per_year if year == 0 else int(new_per_year * 1.5)
        for _ in range(n):
            first = year * DAYS + rng.randrange(DAYS)
            # Each customer has their own appetite (gamma mixing, mean = rate).
            lam = rng.gammavariate(2.0, rate_per_year / 2.0) / DAYS
            days, t = [first], first
            while lam > 0:
                t += rng.expovariate(lam)
                if t >= 2 * DAYS:
                    break
                days.append(int(t))
            log[cid] = days
            cid += 1
    return log


def mode_annual(r):
    return "acquisition" if r < 40 else "hybrid" if r < 60 else "loyalty"


def mode_90(r):
    return "acquisition" if r < 15 else "hybrid" if r <= 30 else "loyalty"


print("Book thresholds (pp. 73-74)")
print("  annual repurchase: <40% acquisition, 40-60% hybrid, 60%+ loyalty")
print("  90-day repurchase: 1-15% acquisition, 15-30% hybrid, over 30% loyalty")
print()
print(f"{'store':<16}{'buyers y1':>10}{'annual':>9}{'mode':>13}{'90-day':>9}{'mode':>13}{'look-alike':>12}")
agree = []
for k, (name, rate, new) in enumerate(STORES):
    log = orders_for(rate, new, seed=2013 + k)
    y1 = {c for c, ds in log.items() if any(d < DAYS for d in ds)}
    y2 = {c for c, ds in log.items() if any(d >= DAYS for d in ds)}
    annual = 100 * len(y1 & y2) / len(y1)
    # 90 days: new buyers whose window closes inside year one.
    newbies = [ds for ds in log.values() if ds[0] < DAYS - 90]
    again = sum(1 for ds in newbies if any(ds[0] < d <= ds[0] + 90 for d in ds[1:]))
    r90 = 100 * again / len(newbies)
    look = 100 * len(y1 & y2) / len(y2)
    agree.append(mode_annual(annual) == mode_90(r90))
    print(f"{name:<16}{len(y1):>10,}{annual:>8.1f}%{mode_annual(annual):>13}{r90:>8.1f}%{mode_90(r90):>13}{look:>11.1f}%")

print()
print("Kevin Hillstrom's 'hard to move' rule (p. 74)")
for base in (30, 38, 55):
    lo, hi = base * 0.9, base * 1.1
    print(f"  annual {base}% varies {lo:.0f}%-{hi:.0f}%: {mode_annual(lo)} to {mode_annual(hi)}")

print()
print("Interpretation")
print(f"  The two rates the book uses agree on the mode for {sum(agree)} of {len(agree)} stores.")
print("  The look-alike divides by this year's buyers; new customers dilute it,")
print("  so a growing store looks less loyal than it is.")
print("  Stores, purchase rates and growth are the vault's model, not book data.")

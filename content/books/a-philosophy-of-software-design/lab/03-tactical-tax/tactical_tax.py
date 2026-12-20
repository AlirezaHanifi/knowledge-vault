"""Tactical tax: every shortcut adds a small permanent cost to every later change.

Illustrates A Philosophy of Software Design, chapter 3 (pp. 13-18, Figure 3.1). The model and its
numbers are the vault's, not the book's: the book says it knows of no data on the curves (p. 16).

Each period a team has one unit of effort. A share `s` of it goes to design investment; the rest
builds features. Without investment the team takes `SHORTCUTS` shortcuts per period; investing
`CLEAN_SHARE` or more of the effort prevents all of them, less prevents a proportional part.
Each shortcut that is taken adds `TAX` to a permanent drag, so a feature costs (1 + TAX * shortcuts)
times as much effort as it did at the start.
"""

PERIODS = 36          # months
SHORTCUTS = 1.0       # shortcuts per period when nothing is invested
CLEAN_SHARE = 0.25    # investment share that prevents every shortcut
TAX = 0.04            # extra cost of a feature per accumulated shortcut
SHARES = [0.0, 0.10, 0.20, 0.30, 0.50]
SHOW = [3, 6, 9, 12, 18, 24, 30, 36]


def progress(share: float) -> list[float]:
    """Cumulative feature progress at the end of each period."""
    debt = 0.0
    total = 0.0
    out = []
    for _ in range(PERIODS):
        total += (1.0 - share) / (1.0 + TAX * debt)
        debt += SHORTCUTS * max(0.0, 1.0 - share / CLEAN_SHARE)
        out.append(total)
    return out


def crossover(curve: list[float], tactical: list[float]) -> str:
    for i, (a, b) in enumerate(zip(curve, tactical), start=1):
        if a >= b:
            return str(i)
    return "none"


def main() -> None:
    curves = {s: progress(s) for s in SHARES}
    tactical = curves[0.0]
    print(f"cumulative progress (features) after each period; {PERIODS} periods in all\n")
    print("period " + "".join(f"{f'{s:.0%} invest':>12}" for s in SHARES))
    for p in SHOW:
        print(f"{p:>6} " + "".join(f"{curves[s][p - 1]:>12.1f}" for s in SHARES))
    print("\nperiod when cumulative progress first catches the tactical curve:")
    for s in SHARES[1:]:
        print(f"  {s:>4.0%} invest: {crossover(curves[s], tactical)}")
    print("\nspeed in the last period, relative to a debt-free team (1.00):")
    for s in SHARES:
        last = curves[s][-1] - curves[s][-2]
        print(f"  {s:>4.0%} invest: {last / (1.0 - s):.2f}")


if __name__ == "__main__":
    main()

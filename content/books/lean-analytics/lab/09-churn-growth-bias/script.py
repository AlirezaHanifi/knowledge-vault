#!/usr/bin/env python3
"""Show why point-in-time denominators distort churn during rapid growth."""

DAYS = 30
DAILY_CHURN = 0.003
START = 100
END = 10_000


def active_curve():
    """A deterministic hockey-stick exposure curve invented by the vault."""
    return [round(START * (END / START) ** (day / (DAYS - 1))) for day in range(DAYS)]


def main():
    book_churn = 26 / 1035
    print("Book February example (pp. 96-97)")
    print(f"  customers at start: {1035:,}")
    print(f"  customers churned: {26}")
    print(f"  monthly churn: {book_churn * 100:.4f}%")
    print(f"  implied average lifetime: {1 / book_churn:.1f} months (about 40)")

    populations = active_curve()
    customer_days = sum(populations)
    expected_churn = customer_days * DAILY_CHURN
    average_denominator = (populations[0] + populations[-1]) / 2
    start_based = expected_churn / populations[0]
    average_based = expected_churn / average_denominator
    exposure_based = expected_churn / customer_days * DAYS

    print("\nHockey-stick exposure model (vault invention)")
    print(f"  days: {DAYS}")
    print(f"  active customers, start -> end: {populations[0]:,} -> {populations[-1]:,}")
    print(f"  simple start/end average: {average_denominator:,.1f}")
    print(f"  customer-days: {customer_days:,}")
    print(f"  expected churn at {DAILY_CHURN * 100:.3f}% per customer-day: {expected_churn:,.2f}")
    print(f"  monthly churn using start denominator: {start_based * 100:.2f}%")
    print(f"  monthly churn using start/end average: {average_based * 100:.2f}%")
    print(f"  daily exposure/cohort rate x 30: {exposure_based * 100:.2f}%")
    print("\nInterpretation")
    print("  The daily/cohort calculation weights exposure throughout the period.")
    print("  Point-in-time denominators mix a whole-period numerator with a snapshot.")
    print("  The growth curve and churn risk are a deterministic vault model, not book data.")


if __name__ == "__main__":
    main()

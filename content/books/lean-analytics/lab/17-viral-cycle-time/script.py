#!/usr/bin/env python3
"""Reproduce Lean Analytics' viral coefficient and Skok cycle-time examples."""


def geometric_total(initial, coefficient, generations):
    """Initial users plus every completed invitation generation."""
    if coefficient == 1:
        return initial * (generations + 1)
    return round(initial * (coefficient ** (generations + 1) - 1) / (coefficient - 1))


def main():
    users = 2_000
    invitations = 5_000
    accepted = 500
    invitation_rate = invitations / users
    acceptance_rate = accepted / invitations
    coefficient = invitation_rate * acceptance_rate

    print("Book invitation example (p. 230)")
    print(f"  existing users: {users:,}")
    print(f"  invitations sent: {invitations:,}")
    print(f"  accepted invitations: {accepted}")
    print(f"  invitation rate: {invitation_rate:.2f}")
    print(f"  acceptance rate: {acceptance_rate * 100:.2f}%")
    print(f"  viral coefficient: {coefficient:.2f}")

    initial = 10
    days = 20
    k = 2
    print("\nDavid Skok cycle-time example (p. 231; initial 10 reconstructed by the vault)")
    totals = {}
    for cycle in (2, 1):
        generations = days // cycle
        total = geometric_total(initial, k, generations)
        totals[cycle] = total
        print(f"  cycle={cycle} day(s): generations={generations}, total users={total:,}")

    assert totals[2] == 20_470
    assert totals[1] == 20_971_510
    print(f"  one-day/two-day total ratio: {totals[1] / totals[2]:.2f}x")
    print("\nModel limits")
    print("  Constant coefficient, no churn, no saturation, and no overlapping networks.")
    print("  The initial 10 users are the vault's reconstruction of the printed totals.")


if __name__ == "__main__":
    main()

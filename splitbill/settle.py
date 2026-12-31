"""Turn balances into the payments that settle them."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Payment:
    """``sender`` pays ``receiver`` this many cents."""

    sender: str
    receiver: str
    amount: int


def settle(balances: dict[str, int]) -> list[Payment]:
    """Payments after which every balance is 0. A positive balance is owed to that person."""
    owed = sorted((amount, name) for name, amount in balances.items() if amount > 0)
    owing = sorted((-amount, name) for name, amount in balances.items() if amount < 0)
    payments: list[Payment] = []
    while owed and owing:
        credit, receiver = owed.pop()
        debt, sender = owing.pop()
        paid = min(credit, debt)
        payments.append(Payment(sender, receiver, paid))
        if credit > paid:
            owed.append((credit - paid, receiver))
    return payments

"""Expenses, how they are split, and who owes what. Every amount is in whole cents."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Expense:
    """What ``payer`` paid for everybody in ``people`` (the payer included, if they took part)."""

    payer: str
    amount: int
    people: tuple[str, ...]


def split_evenly(amount: int, people: tuple[str, ...]) -> dict[str, int]:
    """Each person's share. The shares always add up to ``amount``: the first people in the
    list pay one cent more when it does not divide evenly."""
    if not people:
        raise ValueError("an expense needs at least one person")
    share, rest = divmod(amount, len(people))
    return {person: share + (1 if i < rest else 0) for i, person in enumerate(people)}


def balances(expenses: list[Expense]) -> dict[str, int]:
    """What each person is owed (positive) or owes (negative). The balances add up to 0."""
    result: dict[str, int] = {}
    for expense in expenses:
        result[expense.payer] = result.get(expense.payer, 0) + expense.amount
        for person, share in split_evenly(expense.amount, expense.people).items():
            result[person] = result.get(person, 0) - share
    return result

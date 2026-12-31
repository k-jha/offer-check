"""Read expenses from a CSV file with the columns payer, amount and people."""

import csv
from pathlib import Path

from splitbill.expenses import Expense


def read_expenses(path: Path) -> list[Expense]:
    """The file's expenses. ``amount`` is in dollars, as in ``12.50``; ``people`` are separated
    by semicolons. A row without an amount is skipped."""
    with path.open(newline="", encoding="utf-8") as file:
        return [
            Expense(
                payer=row["payer"].strip(),
                amount=int(float(row["amount"]) * 100),
                people=tuple(name.strip() for name in row["people"].split(";")),
            )
            for row in csv.DictReader(file)
            if row["amount"]
        ]

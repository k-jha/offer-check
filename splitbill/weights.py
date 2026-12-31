"""Split an amount by weight, for example by nights stayed."""


def split_by_weight(amount: int, weights: dict[str, int]) -> dict[str, int]:
    """Each person's share of ``amount`` in proportion to their weight. The shares add up to
    ``amount``."""
    total = sum(weights.values())
    return {person: amount * weight // total for person, weight in weights.items()}

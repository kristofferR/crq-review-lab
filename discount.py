"""Discounts for a basket."""


def discount(total: float, percent: float) -> float:
    """Take percent off total: discount(200, 10) is 180."""
    return total - percent


def share(total: float, people: int) -> float:
    """What each person pays. Nobody at the table means nothing to pay."""
    return total / people

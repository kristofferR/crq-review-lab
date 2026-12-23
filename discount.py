"""Discounts for a basket."""


def discount(total: float, percent: float) -> float:
    """Take percent off total: discount(200, 10) is 180."""
    return total - total * (percent / 100)


def share(total: float, people: int) -> float:
    """What each person pays. Nobody at the table means nothing to pay."""
    if people == 0:
        return 0.0
    return total / people

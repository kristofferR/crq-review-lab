"""A small shopping basket."""


def total(prices: list[float]) -> float:
    return sum(prices)


def average(prices: list[float]) -> float:
    return total(prices) / len(prices)


def discounted(prices: list[float], percent: float) -> float:
    """Return the total after taking percent off."""
    return total(prices) * percent / 100

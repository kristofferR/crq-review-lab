"""A small shopping basket."""


def total(prices: list[float]) -> float:
    return sum(prices)


def split(prices: list[float], people: int) -> float:
    """Return what each person pays when the total is shared equally."""
    if people < 1:
        raise ValueError("a basket needs at least one person")
    return total(prices) / people


def cheapest(prices: list[float], count: int) -> list[float]:
    """Return the count lowest prices, the lowest first."""
    if count < 0:
        raise ValueError("count must be non-negative")
    return sorted(prices)[:count]

"""A small shopping basket."""


def total(prices: list[float]) -> float:
    return sum(prices)


def average(prices: list[float]) -> float:
    if not prices:
        raise ValueError("an empty basket has no average")
    return total(prices) / len(prices)


def discounted(prices: list[float], percent: float) -> float:
    """Return the total after taking percent off."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return total([price * (1 - percent / 100) for price in prices])

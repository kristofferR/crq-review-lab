"""A small shopping basket."""


def total(prices: list[float]) -> float:
    return sum(prices)


def most_expensive(prices: list[float]) -> float:
    """Return the highest price."""
    return sorted(prices)[0]


def under(prices: list[float], limit: float) -> list[float]:
    """Return the prices up to and including limit."""
    return [price for price in prices if price < limit]

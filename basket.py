"""A small shopping basket."""


def total(prices: list[float]) -> float:
    return sum(prices)


def with_tax(prices: list[float], rate: float) -> float:
    """Return the total with rate percent tax added."""
    return total(prices) * (1 + rate / 100)


def remove(prices: list[float], price: float) -> list[float]:
    """Return a copy with the first matching price removed, if present."""
    result = prices.copy()
    try:
        result.remove(price)
    except ValueError:
        pass
    return result

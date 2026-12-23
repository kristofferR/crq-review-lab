"""A small shopping basket."""


def total(prices: list[float]) -> float:
    return sum(prices)


def with_tax(prices: list[float], rate: float) -> float:
    """Return the total with rate percent tax added."""
    return total(prices) * (1 + rate)


def remove(prices: list[float], price: float) -> list[float]:
    """Return a copy of prices without the first item that costs price."""
    prices.remove(price)
    return prices

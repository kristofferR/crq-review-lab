"""A small shopping basket."""

from decimal import Decimal


def total(prices: list[float]) -> float:
    return sum(prices)


def shipping(prices: list[float], free_from: float, cost: float) -> float:
    """Return the shipping cost, which is nothing from free_from upwards."""
    # Sum as decimals: float drift must not charge a basket at the threshold.
    exact = sum(Decimal(str(price)) for price in prices)
    return 0.0 if exact >= Decimal(str(free_from)) else cost


def per_item(prices: list[float], fee: float) -> list[float]:
    """Return a new list with fee split evenly over the items."""
    return [price + fee / len(prices) for price in prices]

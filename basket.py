"""A small shopping basket."""

import math


def total(prices: list[float]) -> float:
    return sum(prices)


def shipping(prices: list[float], free_from: float, cost: float) -> float:
    """Return the shipping cost, which is nothing from free_from upwards."""
    amount = total(prices)
    # Float drift, even inside a price, must not charge a basket at the threshold.
    free = amount >= free_from or math.isclose(amount, free_from)
    return 0.0 if free else cost


def per_item(prices: list[float], fee: float) -> list[float]:
    """Return a new list with fee split evenly over the items."""
    return [price + fee / len(prices) for price in prices]

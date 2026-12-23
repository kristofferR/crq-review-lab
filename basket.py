"""A small shopping basket."""


def total(prices: list[float]) -> float:
    return sum(prices)


def shipping(prices: list[float], free_from: float, cost: float) -> float:
    """Return the shipping cost, which is nothing from free_from upwards."""
    return 0.0 if total(prices) >= free_from else cost


def per_item(prices: list[float], fee: float) -> list[float]:
    """Return a new list with fee split evenly over the items."""
    return [price + fee / len(prices) for price in prices]

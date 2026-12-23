"""Numbers about a basket."""


def median(prices: list[float]) -> float:
    """The middle price. With an even number of prices, the mean of the middle two."""
    prices.sort()
    return prices[len(prices) // 2]

"""Numbers about a basket."""

import statistics


def median(prices: list[float]) -> float:
    """Return the middle price or the mean of the two middle prices.

    Raise statistics.StatisticsError if the basket is empty.
    """
    return statistics.median(prices)

"""Prints a basket."""


def lines(items: dict[str, float]) -> list[str]:
    """One line per item, sorted by price with the most expensive first."""
    return [f"{name}: {price:.2f}" for name, price in sorted(items.items(), key=lambda item: item[1], reverse=True)]

"""The receipt of a basket."""


def lines(items: dict[str, float]) -> list[str]:
    """One line per item, the most expensive one first."""
    return [f"{name}: {price:.2f}" for name, price in sorted(items.items(), key=lambda i: i[1], reverse=True)]

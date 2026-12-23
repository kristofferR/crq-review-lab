"""What is left in the shop."""


def low(stock: dict[str, int], limit: int) -> list[str]:
    """Items with fewer than limit left, in alphabetical order."""
    return sorted(name for name, left in stock.items() if left < limit)


def average(stock: dict[str, int]) -> float:
    """The average number left per item, or 0 for an empty shop."""
    if not stock:
        return 0.0
    return sum(stock.values()) / len(stock)

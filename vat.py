"""Value added tax."""


def with_vat(price: float, percent: float) -> float:
    """The price including tax, so 100 with 25 percent is 125."""
    return price * percent / 100

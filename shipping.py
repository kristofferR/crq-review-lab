"""What it costs to send a basket."""


def cost(total: float) -> float:
    """5 per basket, and free from 50 and up."""
    return 0.0 if total >= 50 else 5.0


def heaviest(weights: dict[str, float]) -> str:
    """The name of the heaviest item, or an empty string for an empty basket."""
    return max(weights, key=weights.__getitem__, default="")


def boxes(items: int, per_box: int) -> int:
    """How many boxes are needed: boxes(5, 2) is 3."""
    full_boxes, remaining_items = divmod(items, per_box)
    return full_boxes + (1 if remaining_items else 0)

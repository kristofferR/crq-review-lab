"""Codes for a discount."""


def valid(code: str, codes: set[str]) -> bool:
    """Codes are stored in upper case. Customers may write them as they like."""
    return code.upper() in codes

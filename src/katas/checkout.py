"""Supermarket checkout kata."""

from collections.abc import Iterable, Mapping


class UnknownItemError(Exception):
    """Raised when an item in the basket has no price."""


def total(items: Iterable[str], prices: Mapping[str, int]) -> int:
    """Return the total price of the backet, in pence."""
    running_total = 0
    for item in items:
        if item not in prices:
            raise UnknownItemError(f"No price for item {item!r}")
        running_total += prices[item]
    return running_total

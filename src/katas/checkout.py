"""Supermarket checkout kata."""

from collections import Counter
from collections.abc import Iterable, Mapping

Offers = Mapping[str, tuple[int, int]]


class UnknownItemError(Exception):
    """Raised when an item in the basket has no price."""


def price_for_item(item: str, count: int, prices: Mapping[str, int], offers: Offers) -> int:
    """Return the price of `count` units of one item, applying any multi-buy offer."""
    unit_price = prices[item]
    if item in offers:
        bundle_size, bundle_price = offers[item]
        bundles = count // bundle_size
        remainder = count % bundle_size
        return bundles * bundle_price + remainder * unit_price
    return count * unit_price


def total(
    items: Iterable[str],
    prices: Mapping[str, int],
    offers: Offers | None = None,
) -> int:
    """Return the total price of the basket, in pence."""
    if offers is None:
        offers = {}
    running_total = 0
    for item, count in Counter(items).items():
        if item not in prices:
            raise UnknownItemError(f"No price for item {item!r}")
        running_total += price_for_item(item, count, prices, offers)
    return running_total

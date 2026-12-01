import pytest

from katas.checkout import UnknownItemError, total

PRICES = {"A": 50, "B": 30, "C": 20, "D": 15}


def test_empty_basket_totals_zero() -> None:
    assert total([], PRICES) == 0


def test_single_item_costs_its_price() -> None:
    assert total(["A"], PRICES) == 50


def test_different_items_are_added_together() -> None:
    assert total(["A", "B", "C", "D"], PRICES) == 115


def test_repeated_items_are_added_together() -> None:
    assert total(["A", "A", "B"], PRICES) == 130


def test_unknown_item_raises_error() -> None:
    with pytest.raises(UnknownItemError, match="Z"):
        total(["Z"], PRICES)

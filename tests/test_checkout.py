import pytest

from katas.checkout import ReceiptLine, UnknownItemError, receipt_lines, total

PRICES = {"A": 50, "B": 30, "C": 20, "D": 15}
OFFERS = {"A": (3, 130), "B": (2, 45), "C": (2, 20)}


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


def test_three_a_get_multibuy_price() -> None:
    assert total(["A", "A", "A"], PRICES, OFFERS) == 130  #


def test_fewer_than_offer_quantity_pays_full_price() -> None:
    assert total(["A", "A"], PRICES, OFFERS) == 100


def test_offer_plus_leftover() -> None:
    assert total(["A", "A", "A", "A"], PRICES, OFFERS) == 180


def test_offer_applies_more_than_once() -> None:
    assert total(["A"] * 6, PRICES, OFFERS) == 260


def test_order_does_not_matter() -> None:
    assert total(["B", "A", "B", "A", "A"], PRICES, OFFERS) == 175


def test_buy_one_get_one_free_on_c() -> None:
    assert total(["C", "C"], PRICES, OFFERS) == 20


def test_buy_one_get_one_free_odd_number() -> None:
    assert total(["C", "C", "C"], PRICES, OFFERS) == 40


def test_receipt_line_for_single_item_without_offer() -> None:
    assert receipt_lines(["B"], PRICES, OFFERS) == [ReceiptLine("B", 1, 30, 0)]


def test_receipt_line_records_offer_saving() -> None:
    assert receipt_lines(["A", "A", "A"], PRICES, OFFERS) == [ReceiptLine("A", 3, 150, 20)]


def test_receipt_line_price_is_full_price_minus_saving() -> None:
    assert ReceiptLine("A", 3, 150, 20).price == 130

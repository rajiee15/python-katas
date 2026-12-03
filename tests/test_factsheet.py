import pytest

from katas.factsheet import (
    Holding,
    ZeroValueFundError,
    rounded_weights,
    sector_weights,
    top_holdings,
    weights,
)


def test_fund_with_one_holding_is_100_percent() -> None:
    assert weights([Holding("Apple", "Technology", 400_000)]) == {"Apple": 100.0}


def test_weights_for_whole_fund() -> None:
    fund = [
        Holding("Apple", "Technology", 400_000),
        Holding("Microsoft", "Technology", 300_000),
        Holding("HSBC", "Financials", 200_000),
        Holding("Shell", "Energy", 100_000),
    ]
    assert weights(fund) == {"Apple": 40.0, "Microsoft": 30.0, "HSBC": 20.0, "Shell": 10.0}


def test_empty_fund_has_no_weights() -> None:
    assert weights([]) == {}


def test_fund_with_zero_total_value_raises_error() -> None:
    with pytest.raises(ZeroValueFundError):
        weights([Holding("Apple", "Technology", 0)])


def test_top_five_holdings_largest_first() -> None:
    fund = [
        Holding("Shell", "Energy", 50_000),
        Holding("Apple", "Technology", 300_000),
        Holding("BP", "Energy", 100_000),
        Holding("Microsoft", "Technology", 250_000),
        Holding("HSBC", "Financials", 200_000),
        Holding("Tesco", "Consumer", 100_000),
    ]
    assert top_holdings(fund) == [
        ("Apple", 30.0),
        ("Microsoft", 25.0),
        ("HSBC", 20.0),
        ("BP", 10.0),
        ("Tesco", 10.0),
    ]


def test_fewer_than_five_holdings_returns_them_all() -> None:
    fund = [Holding("Apple", "Technology", 600_000), Holding("HSBC", "Financials", 400_000)]
    assert top_holdings(fund) == [("Apple", 60.0), ("HSBC", 40.0)]


def test_sector_weights_add_up_holdings_in_same_sector() -> None:
    fund = [
        Holding("Apple", "Technology", 400_000),
        Holding("HSBC", "Financials", 200_000),
        Holding("Microsoft", "Technology", 300_000),
        Holding("Shell", "Energy", 100_000),
    ]
    assert sector_weights(fund) == [
        ("Technology", 70.0),
        ("Financials", 20.0),
        ("Energy", 10.0),
    ]


def test_sector_weights_for_empty_fund() -> None:
    assert sector_weights([]) == []


def test_rounded_weights_add_up_to_exactly_100() -> None:
    fund = [
        Holding("A", "Technology", 100),
        Holding("B", "Energy", 100),
        Holding("C", "Financials", 100),
    ]
    result = rounded_weights(fund)
    assert result == {"A": 33.4, "B": 33.3, "C": 33.3}
    assert round(sum(result.values()), 1) == 100.0


def test_rounded_weights_leave_clean_numbers_alone() -> None:
    fund = [Holding("Apple", "Technology", 600_000), Holding("HSBC", "Financials", 400_000)]
    assert rounded_weights(fund) == {"Apple": 60.0, "HSBC": 40.0}


def test_rounded_weights_for_empty_fund() -> None:
    assert rounded_weights([]) == {}

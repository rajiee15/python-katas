#
# decimals,will always be 3 chract currency

from decimal import Decimal

from katas.pair_programming import TradeEvent, net_balances


def test_trade_event_holds_both_sides() -> None:
    trade = TradeEvent("T1", "USD", Decimal("1000"), "GBP", Decimal("770"))
    assert trade.bought_currency == "USD"
    assert trade.sold_amount == Decimal("770")


def test_balances_accum_across_trades() -> None:
    trades = [
        TradeEvent("T1", "USD", Decimal("1000"), "GBP", Decimal("770")),
        TradeEvent("T2", "GBP", Decimal("500"), "USD", Decimal("500")),
        TradeEvent("T3", "USD", Decimal("200"), "EUR", Decimal("185.50")),
    ]

    assert net_balances(trades) == {
        "USD": Decimal("700"),
        "GBP": Decimal("-270"),
        "EUR": Decimal("-185.50"),
    }

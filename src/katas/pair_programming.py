#

from dataclasses import dataclass
from decimal import Decimal


@dataclass
class TradeEvent:
    trade_id: str
    bought_currency: str
    bought_amount: Decimal
    sold_currency: str
    sold_amount: Decimal


def net_balances(trades: list[TradeEvent]) -> dict[str, Decimal]:
    balances: dict[str, Decimal] = {}
    for trade in trades:
        balances[trade.bought_currency] = (
            balances.get(trade.bought_currency, Decimal("0")) + trade.bought_amount
        )
        balances[trade.sold_currency] = (
            balances.get(trade.sold_currency, Decimal("0")) - trade.sold_amount
        )

    return balances

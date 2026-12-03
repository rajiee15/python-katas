"""Fund factsheet kata."""

from dataclasses import dataclass


class ZeroValueFundError(Exception):
    """Raised when a fund has holdings but a total value of zero."""


@dataclass(frozen=True)
class Holding:
    """One position in the fund. Market value is in whole pounds."""

    name: str
    sector: str
    market_value: int


def weights(holdings: list[Holding]) -> dict[str, float]:
    """Return each holding's percentage of the total fund value."""
    total = sum(holding.market_value for holding in holdings)
    if holdings and total == 0:
        raise ZeroValueFundError("Fund has holdings but a total value of zero")
    result = {}
    for holding in holdings:
        result[holding.name] = holding.market_value / total * 100
    return result


def top_holdings(holdings: list[Holding], n: int = 5) -> list[tuple[str, float]]:
    """Return the n largest holdings by weight, largest first."""
    ranked = sorted(weights(holdings).items(), key=lambda pair: pair[1], reverse=True)
    return ranked[:n]


def sector_weights(holdings: list[Holding]) -> list[tuple[str, float]]:
    """Return each sector's percentage of the fund, largest first."""
    total = sum(holding.market_value for holding in holdings)
    if holdings and total == 0:
        raise ZeroValueFundError("Fund has holdings but a total value of zero")
    sector_totals: dict[str, int] = {}
    for holding in holdings:
        sector_totals[holding.sector] = sector_totals.get(holding.sector, 0) + holding.market_value
    result = []
    for sector, value in sector_totals.items():
        result.append((sector, value / total * 100))
    return sorted(result, key=lambda pair: pair[1], reverse=True)


def rounded_weights(holdings: list[Holding]) -> dict[str, float]:
    """Return weights rounded to 1 decimal place that add up to exactly 100.0."""
    raw = weights(holdings)
    if not raw:
        return {}
    # Work in tenths of a percent as whole numbers, so the maths is exact.
    tenths = {name: round(weight * 10) for name, weight in raw.items()}
    difference = 1000 - sum(tenths.values())
    largest = max(tenths, key=lambda name: tenths[name])
    tenths[largest] += difference
    return {name: value / 10 for name, value in tenths.items()}

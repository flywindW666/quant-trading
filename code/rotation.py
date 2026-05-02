"""ETF rotation strategy helpers."""

from __future__ import annotations

import numpy as np
import pandas as pd


def month_end_index(prices: pd.DataFrame) -> pd.DatetimeIndex:
    """Actual month-end trading dates from a daily price matrix."""
    return prices.resample("ME").last().index


def etf_rotation_positions(
    prices: pd.DataFrame,
    momentum_window: int = 63,
    defensive_asset: str = "CASH",
    top_n: int = 1,
) -> pd.DataFrame:
    """Create daily positions for a monthly ETF rotation strategy.

    Signal is formed at month-end and applied from the next trading day.
    If best momentum <= 0, hold defensive asset. If defensive_asset == CASH,
    all risky asset weights are zero.
    """
    if top_n != 1:
        raise NotImplementedError("This beginner helper currently supports top_n=1 only")

    momentum = prices.pct_change(momentum_window)
    month_end_mom = momentum.resample("ME").last()

    best_asset = month_end_mom.idxmax(axis=1)
    best_mom = month_end_mom.max(axis=1)
    best_asset = best_asset.where(best_mom > 0, defensive_asset)

    signal = pd.DataFrame(0.0, index=month_end_mom.index, columns=prices.columns)
    for dt, asset in best_asset.dropna().items():
        if asset in signal.columns:
            signal.loc[dt, asset] = 1.0
        # CASH means all zero weights

    # Map monthly signal to daily positions. Shift one trading day to avoid look-ahead.
    daily_signal = signal.reindex(prices.index, method="ffill").fillna(0.0)
    positions = daily_signal.shift(1).fillna(0.0)
    return positions


def portfolio_returns(prices: pd.DataFrame, positions: pd.DataFrame, fee_rate: float = 0.001) -> pd.Series:
    """Daily portfolio returns after transaction costs."""
    returns = prices.pct_change().fillna(0)
    gross = (positions * returns).sum(axis=1)
    turnover = positions.diff().abs().sum(axis=1).fillna(0)
    cost = turnover * fee_rate
    return gross - cost

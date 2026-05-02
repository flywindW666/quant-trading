"""Minimal backtesting helpers for the 12-week quant course."""

from __future__ import annotations

import pandas as pd


def backtest_ma(df: pd.DataFrame, short_window: int = 20, long_window: int = 60, fee_rate: float = 0.001, price_col: str = "Adj Close") -> pd.DataFrame:
    """Long-only moving-average timing strategy.

    Rule:
    - short MA > long MA: hold asset
    - otherwise: hold cash

    Important:
    - signal is shifted by 1 day to avoid look-ahead bias
    - fee is charged when position changes
    """
    if short_window >= long_window:
        raise ValueError("short_window must be smaller than long_window")

    data = df.copy().dropna(subset=[price_col])
    price = data[price_col]

    data["ma_short"] = price.rolling(short_window).mean()
    data["ma_long"] = price.rolling(long_window).mean()
    data["signal"] = (data["ma_short"] > data["ma_long"]).astype(int)
    data["position"] = data["signal"].shift(1).fillna(0)

    data["asset_ret"] = price.pct_change().fillna(0)
    data["trade"] = data["position"].diff().abs().fillna(0)
    data["cost"] = data["trade"] * fee_rate
    data["strategy_ret"] = data["position"] * data["asset_ret"] - data["cost"]
    data["strategy_equity"] = (1 + data["strategy_ret"]).cumprod()
    data["buy_hold_equity"] = (1 + data["asset_ret"]).cumprod()

    return data


def backtest_bollinger_mean_reversion(df: pd.DataFrame, window: int = 20, entry_z: float = -2.0, exit_z: float = 0.0, fee_rate: float = 0.001, price_col: str = "Adj Close") -> pd.DataFrame:
    """Simple long-only Bollinger/z-score mean reversion strategy."""
    data = df.copy().dropna(subset=[price_col])
    price = data[price_col]

    data["ma"] = price.rolling(window).mean()
    data["std"] = price.rolling(window).std()
    data["z"] = (price - data["ma"]) / data["std"]

    position = []
    current = 0
    for z in data["z"]:
        if pd.isna(z):
            position.append(0)
            continue
        if current == 0 and z < entry_z:
            current = 1
        elif current == 1 and z > exit_z:
            current = 0
        position.append(current)

    data["raw_position"] = position
    data["position"] = data["raw_position"].shift(1).fillna(0)
    data["asset_ret"] = price.pct_change().fillna(0)
    data["trade"] = data["position"].diff().abs().fillna(0)
    data["cost"] = data["trade"] * fee_rate
    data["strategy_ret"] = data["position"] * data["asset_ret"] - data["cost"]
    data["strategy_equity"] = (1 + data["strategy_ret"]).cumprod()
    data["buy_hold_equity"] = (1 + data["asset_ret"]).cumprod()

    return data

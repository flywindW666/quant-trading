"""Risk management helpers."""

from __future__ import annotations

import numpy as np
import pandas as pd

TRADING_DAYS = 252


def volatility_target_weights(returns: pd.Series, target_vol: float = 0.12, window: int = 20, max_weight: float = 1.0) -> pd.Series:
    """Weight multiplier based on realized volatility."""
    realized_vol = returns.rolling(window).std() * np.sqrt(TRADING_DAYS)
    weight = target_vol / realized_vol
    return weight.clip(lower=0, upper=max_weight).shift(1).fillna(0)


def apply_max_drawdown_stop(returns: pd.Series, max_drawdown_limit: float = -0.2) -> pd.Series:
    """Set returns to zero after drawdown breaches threshold.

    This is intentionally simple for learning. Real implementations need a
    restart rule; otherwise the strategy stays stopped forever.
    """
    equity = (1 + returns.fillna(0)).cumprod()
    dd = equity / equity.cummax() - 1
    active = (dd > max_drawdown_limit).shift(1).fillna(True)
    return returns.where(active, 0)

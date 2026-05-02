"""Performance metrics for beginner quant trading exercises."""

from __future__ import annotations

import numpy as np
import pandas as pd

TRADING_DAYS = 252


def equity_curve(returns: pd.Series) -> pd.Series:
    """Convert periodic returns into an equity curve starting at 1.0."""
    returns = returns.fillna(0)
    return (1 + returns).cumprod()


def drawdown_series(equity: pd.Series) -> pd.Series:
    """Drawdown series from an equity curve."""
    running_max = equity.cummax()
    return equity / running_max - 1


def max_drawdown(returns: pd.Series) -> float:
    """Maximum drawdown from returns."""
    return float(drawdown_series(equity_curve(returns)).min())


def performance_report(returns: pd.Series, risk_free_rate: float = 0.02) -> dict:
    """Return common performance metrics for a daily-return series."""
    returns = returns.dropna()
    if returns.empty:
        raise ValueError("returns is empty")

    equity = equity_curve(returns)
    total_return = float(equity.iloc[-1] - 1)
    years = len(returns) / TRADING_DAYS
    annual_return = float(equity.iloc[-1] ** (1 / years) - 1) if years > 0 else np.nan
    annual_vol = float(returns.std() * np.sqrt(TRADING_DAYS))

    dd = drawdown_series(equity)
    mdd = float(dd.min())

    daily_rf = risk_free_rate / TRADING_DAYS
    excess = returns - daily_rf
    sharpe = float(excess.mean() / excess.std() * np.sqrt(TRADING_DAYS)) if excess.std() != 0 else np.nan
    calmar = float(annual_return / abs(mdd)) if mdd != 0 else np.nan

    return {
        "total_return": total_return,
        "annual_return": annual_return,
        "annual_vol": annual_vol,
        "max_drawdown": mdd,
        "sharpe": sharpe,
        "calmar": calmar,
    }


def format_report(report: dict) -> pd.Series:
    """Pretty percent formatting for quick notebook display."""
    return pd.Series({
        "Total Return": f"{report['total_return']:.2%}",
        "Annual Return": f"{report['annual_return']:.2%}",
        "Annual Vol": f"{report['annual_vol']:.2%}",
        "Max Drawdown": f"{report['max_drawdown']:.2%}",
        "Sharpe": f"{report['sharpe']:.2f}",
        "Calmar": f"{report['calmar']:.2f}",
    })

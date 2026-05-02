import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from performance import drawdown_series, equity_curve, max_drawdown, performance_report


def test_equity_curve_basic():
    ret = pd.Series([0.1, -0.1, 0.0])
    eq = equity_curve(ret)
    assert round(eq.iloc[-1], 6) == 0.99


def test_drawdown_basic():
    eq = pd.Series([1.0, 1.2, 0.9, 1.3])
    dd = drawdown_series(eq)
    assert round(dd.min(), 6) == -0.25


def test_max_drawdown_basic():
    ret = pd.Series([0.2, -0.25, 0.1])
    assert round(max_drawdown(ret), 6) == -0.25


def test_performance_report_keys():
    ret = pd.Series([0.01] * 300)
    report = performance_report(ret)
    assert {"total_return", "annual_return", "annual_vol", "max_drawdown", "sharpe", "calmar"}.issubset(report)

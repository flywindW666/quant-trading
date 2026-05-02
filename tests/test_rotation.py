import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from rotation import etf_rotation_positions, portfolio_returns


def test_rotation_positions_shape():
    idx = pd.date_range("2020-01-01", periods=180, freq="D")
    prices = pd.DataFrame({
        "A": range(100, 280),
        "B": range(200, 380),
    }, index=idx, dtype=float)
    pos = etf_rotation_positions(prices, momentum_window=20)
    assert pos.shape == prices.shape
    assert (pos.sum(axis=1) <= 1).all()


def test_portfolio_returns_length():
    idx = pd.date_range("2020-01-01", periods=40, freq="D")
    prices = pd.DataFrame({"A": range(100, 140)}, index=idx, dtype=float)
    positions = pd.DataFrame({"A": [0] + [1] * 39}, index=idx, dtype=float)
    ret = portfolio_returns(prices, positions)
    assert len(ret) == len(prices)

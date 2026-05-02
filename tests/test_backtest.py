import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from backtest import backtest_ma, backtest_bollinger_mean_reversion


def sample_df():
    idx = pd.date_range("2020-01-01", periods=260, freq="D")
    price = pd.Series(range(100, 360), index=idx, dtype=float)
    return pd.DataFrame({"Adj Close": price})


def test_backtest_ma_columns():
    bt = backtest_ma(sample_df(), 5, 20)
    assert "strategy_ret" in bt.columns
    assert "strategy_equity" in bt.columns
    assert bt["position"].iloc[0] == 0


def test_bollinger_columns():
    bt = backtest_bollinger_mean_reversion(sample_df(), window=20)
    assert "z" in bt.columns
    assert "strategy_ret" in bt.columns

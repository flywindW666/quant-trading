"""Week 01 sample solution: compare multiple assets."""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from data import build_price_matrix
from performance import drawdown_series, performance_report


def main():
    symbols = ["SPY", "QQQ", "TLT", "GLD"]
    prices = build_price_matrix(symbols, "2015-01-01", "2025-01-01", cache_dir="data")
    returns = prices.pct_change().fillna(0)
    equity = (1 + returns).cumprod()

    reports = pd.DataFrame({s: performance_report(returns[s]) for s in symbols}).T
    print(reports)

    equity.plot(figsize=(12, 5), grid=True, title="Equity Curves")
    plt.show()

    dd = equity.apply(drawdown_series)
    dd.plot(figsize=(12, 5), grid=True, title="Drawdowns")
    plt.show()

    print("\n复盘提示：不要只看收益最高，也要看最大回撤和波动。")


if __name__ == "__main__":
    main()

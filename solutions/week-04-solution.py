"""Week 04 sample solution: moving-average parameter comparison."""

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))

from backtest import backtest_ma
from data import download_yfinance
from performance import performance_report


def main():
    df = download_yfinance("SPY", "2010-01-01", "2025-01-01")
    params = [(5, 20), (10, 60), (20, 120), (50, 200)]
    rows = []

    for short, long in params:
        bt = backtest_ma(df, short, long, fee_rate=0.001)
        report = performance_report(bt["strategy_ret"])
        rows.append({
            "short": short,
            "long": long,
            "trades": int(bt["trade"].sum()),
            **report,
        })

    result = pd.DataFrame(rows)
    print(result.sort_values("calmar", ascending=False))
    print("\n复盘提示：最佳参数不是结论，参数附近是否稳定才是重点。")


if __name__ == "__main__":
    main()

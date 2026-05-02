"""A-share ETF rotation demo using AkShare.

ETF examples:
- 510300: 沪深300ETF
- 510500: 中证500ETF
- 159915: 创业板ETF
- 512100: 中证1000ETF
- 511010: 国债ETF

This script is for learning only, not investment advice.
"""

import matplotlib.pyplot as plt

from ashare_data import build_cn_etf_price_matrix
from performance import drawdown_series, format_report, performance_report
from rotation import etf_rotation_positions, portfolio_returns


def main():
    symbols = ["510300", "510500", "159915", "512100", "511010"]
    prices = build_cn_etf_price_matrix(symbols, start="20150101", end=None, cache_dir="data/cn_etf")

    positions = etf_rotation_positions(prices, momentum_window=60, defensive_asset="CASH")
    strategy_ret = portfolio_returns(prices, positions, fee_rate=0.001)
    strategy_equity = (1 + strategy_ret).cumprod()

    benchmark = "510300"
    benchmark_ret = prices[benchmark].pct_change().fillna(0)
    benchmark_equity = (1 + benchmark_ret).cumprod()

    print("CN ETF Rotation")
    print(format_report(performance_report(strategy_ret)))
    print(f"\n{benchmark} Buy & Hold")
    print(format_report(performance_report(benchmark_ret)))

    plt.figure(figsize=(12, 5))
    plt.plot(strategy_equity.index, strategy_equity, label="CN ETF Rotation")
    plt.plot(benchmark_equity.index, benchmark_equity, label=f"{benchmark} Buy & Hold")
    plt.legend()
    plt.grid(True)
    plt.title("A-share ETF Rotation Equity Curve")
    plt.show()

    plt.figure(figsize=(12, 4))
    plt.plot(strategy_equity.index, drawdown_series(strategy_equity), label="Rotation DD")
    plt.plot(benchmark_equity.index, drawdown_series(benchmark_equity), label=f"{benchmark} DD")
    plt.legend()
    plt.grid(True)
    plt.title("Drawdown")
    plt.show()

    print("\nLatest position:")
    print(positions.iloc[-1][positions.iloc[-1] > 0])


if __name__ == "__main__":
    main()

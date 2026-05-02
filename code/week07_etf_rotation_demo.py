"""Week 07 demo: monthly ETF rotation strategy."""

import matplotlib.pyplot as plt

from data import build_price_matrix
from performance import drawdown_series, format_report, performance_report
from rotation import etf_rotation_positions, portfolio_returns


def main():
    symbols = ["SPY", "QQQ", "TLT", "GLD", "VNQ"]
    prices = build_price_matrix(symbols, start="2010-01-01", end="2025-01-01", cache_dir="data")

    positions = etf_rotation_positions(prices, momentum_window=63, defensive_asset="CASH")
    strategy_ret = portfolio_returns(prices, positions, fee_rate=0.001)
    strategy_equity = (1 + strategy_ret).cumprod()

    spy_ret = prices["SPY"].pct_change().fillna(0)
    spy_equity = (1 + spy_ret).cumprod()

    print("ETF Rotation")
    print(format_report(performance_report(strategy_ret)))
    print("\nSPY Buy & Hold")
    print(format_report(performance_report(spy_ret)))

    plt.figure(figsize=(12, 5))
    plt.plot(strategy_equity.index, strategy_equity, label="ETF Rotation")
    plt.plot(spy_equity.index, spy_equity, label="SPY Buy & Hold")
    plt.legend()
    plt.grid(True)
    plt.title("Equity Curve")
    plt.show()

    plt.figure(figsize=(12, 4))
    plt.plot(strategy_equity.index, drawdown_series(strategy_equity), label="ETF Rotation DD")
    plt.plot(spy_equity.index, drawdown_series(spy_equity), label="SPY DD")
    plt.legend()
    plt.grid(True)
    plt.title("Drawdown")
    plt.show()

    print("\nLatest position:")
    print(positions.iloc[-1][positions.iloc[-1] > 0])


if __name__ == "__main__":
    main()

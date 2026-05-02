"""Week 04 demo: moving-average strategy backtest."""

import matplotlib.pyplot as plt
import yfinance as yf

from backtest import backtest_ma
from performance import format_report, performance_report, drawdown_series


def main():
    df = yf.download("SPY", start="2010-01-01", end="2025-01-01", auto_adjust=False)
    result = backtest_ma(df, short_window=20, long_window=120, fee_rate=0.001)

    print("Strategy")
    print(format_report(performance_report(result["strategy_ret"])))
    print("\nBuy & Hold")
    print(format_report(performance_report(result["asset_ret"])))

    plt.figure(figsize=(12, 5))
    plt.plot(result.index, result["strategy_equity"], label="MA Strategy")
    plt.plot(result.index, result["buy_hold_equity"], label="Buy & Hold")
    plt.legend()
    plt.grid(True)
    plt.title("Equity Curves")
    plt.show()

    plt.figure(figsize=(12, 4))
    plt.plot(result.index, drawdown_series(result["strategy_equity"]), label="MA Strategy DD")
    plt.plot(result.index, drawdown_series(result["buy_hold_equity"]), label="Buy & Hold DD")
    plt.legend()
    plt.grid(True)
    plt.title("Drawdown")
    plt.show()


if __name__ == "__main__":
    main()

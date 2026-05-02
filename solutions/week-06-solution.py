import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from backtest import backtest_bollinger_mean_reversion
from data import download_yfinance
from performance import format_report, performance_report


def main():
    df = download_yfinance("SPY", "2010-01-01", "2025-01-01")
    for window in [10, 20, 60]:
        bt = backtest_bollinger_mean_reversion(df, window=window, entry_z=-2, exit_z=0)
        print(f"\nWindow={window}")
        print(format_report(performance_report(bt["strategy_ret"])))


if __name__ == "__main__":
    main()

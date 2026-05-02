import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from backtest import backtest_ma
from data import download_yfinance
from performance import format_report, performance_report


def main():
    df = download_yfinance("SPY", "2010-01-01", "2025-01-01")
    for name, part in [("train", df.loc[:"2018-12-31"]), ("test", df.loc["2019-01-01":])]:
        bt = backtest_ma(part, 20, 120)
        print(f"\n{name}")
        print(format_report(performance_report(bt["strategy_ret"])))


if __name__ == "__main__":
    main()

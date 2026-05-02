import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from backtest import backtest_ma
from data import download_yfinance
from performance import performance_report


def main():
    df = download_yfinance("SPY", "2010-01-01", "2025-01-01")
    rows = []
    for short in [5, 10, 20, 40, 50]:
        for long in [60, 120, 200]:
            if short >= long:
                continue
            bt = backtest_ma(df, short, long)
            rows.append({"short": short, "long": long, **performance_report(bt["strategy_ret"])})
    res = pd.DataFrame(rows).sort_values("calmar", ascending=False)
    print(res)


if __name__ == "__main__":
    main()

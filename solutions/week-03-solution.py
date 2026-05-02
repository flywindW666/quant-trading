import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from data import download_yfinance


def main():
    df = download_yfinance("SPY", "2010-01-01", "2025-01-01")
    price = df["Adj Close"]
    df["signal"] = price.pct_change(20)
    df["future_ret_5"] = price.shift(-5) / price - 1
    valid = df[["signal", "future_ret_5"]].dropna()
    print("Correlation:")
    print(valid.corr())
    valid["group"] = pd.qcut(valid["signal"], 5, labels=False)
    print("\nGrouped future returns:")
    print(valid.groupby("group")["future_ret_5"].mean())

    train = valid.loc[:"2018-12-31"]
    test = valid.loc["2019-01-01":]
    print("\nTrain group mean:")
    print(train.groupby("group")["future_ret_5"].mean())
    print("\nTest group mean:")
    print(test.groupby("group")["future_ret_5"].mean())


if __name__ == "__main__":
    main()

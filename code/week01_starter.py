"""Week 01 starter script: download data and draw a basic equity curve."""

import matplotlib.pyplot as plt
import yfinance as yf


def main():
    symbol = "SPY"
    df = yf.download(symbol, start="2015-01-01", end="2025-01-01", auto_adjust=False)
    df = df.sort_index().dropna(how="all")

    price_col = "Adj Close"
    df["ret"] = df[price_col].pct_change()
    df["equity"] = (1 + df["ret"].fillna(0)).cumprod()

    print(df.head())
    print(df.tail())

    plt.figure(figsize=(12, 5))
    plt.plot(df.index, df[price_col])
    plt.title(f"{symbol} Adjusted Close")
    plt.grid(True)
    plt.show()

    plt.figure(figsize=(12, 5))
    plt.plot(df.index, df["equity"])
    plt.title(f"{symbol} Buy & Hold Equity Curve")
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    main()

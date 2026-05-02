"""Week 09 demo: ETF rotation with simple volatility targeting."""

import matplotlib.pyplot as plt

from data import build_price_matrix
from performance import drawdown_series, format_report, performance_report
from risk import volatility_target_weights
from rotation import etf_rotation_positions, portfolio_returns


def main():
    symbols = ["SPY", "QQQ", "TLT", "GLD", "VNQ"]
    prices = build_price_matrix(symbols, start="2010-01-01", end="2025-01-01", cache_dir="data")

    positions = etf_rotation_positions(prices, momentum_window=63, defensive_asset="CASH")
    raw_ret = portfolio_returns(prices, positions, fee_rate=0.001)

    weight = volatility_target_weights(raw_ret, target_vol=0.12, window=20, max_weight=1.0)
    risk_ret = raw_ret * weight

    raw_equity = (1 + raw_ret).cumprod()
    risk_equity = (1 + risk_ret).cumprod()

    print("Raw ETF Rotation")
    print(format_report(performance_report(raw_ret)))
    print("\nVol Target ETF Rotation")
    print(format_report(performance_report(risk_ret)))

    plt.figure(figsize=(12, 5))
    plt.plot(raw_equity.index, raw_equity, label="Raw Rotation")
    plt.plot(risk_equity.index, risk_equity, label="Vol Target Rotation")
    plt.legend()
    plt.grid(True)
    plt.title("Equity Curve")
    plt.show()

    plt.figure(figsize=(12, 4))
    plt.plot(raw_equity.index, drawdown_series(raw_equity), label="Raw DD")
    plt.plot(risk_equity.index, drawdown_series(risk_equity), label="Vol Target DD")
    plt.legend()
    plt.grid(True)
    plt.title("Drawdown")
    plt.show()


if __name__ == "__main__":
    main()

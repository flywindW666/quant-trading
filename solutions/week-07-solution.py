import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from data import build_price_matrix
from performance import format_report, performance_report
from rotation import etf_rotation_positions, portfolio_returns


def main():
    prices = build_price_matrix(["SPY", "QQQ", "TLT", "GLD", "VNQ"], "2010-01-01", "2025-01-01", cache_dir="data")
    pos = etf_rotation_positions(prices, momentum_window=63, defensive_asset="CASH")
    ret = portfolio_returns(prices, pos)
    print(format_report(performance_report(ret)))
    print("Latest holding:")
    print(pos.iloc[-1][pos.iloc[-1] > 0])


if __name__ == "__main__":
    main()

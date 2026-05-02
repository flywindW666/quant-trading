"""Paper rebalance runner for the final ETF rotation strategy.

This simulates one rebalance using the latest signal and latest close prices.
It does not send real broker orders.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
COURSE_ROOT = ROOT.parent
sys.path.insert(0, str(COURSE_ROOT / "code"))

from data import build_price_matrix
from paper_account import PaperAccount, append_account_row, append_trades
from rotation import etf_rotation_positions

STATE_PATH = ROOT / "logs" / "paper_account_state.json"


def load_config():
    with open(ROOT / "config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_account(initial_cash: float, fee_rate: float) -> PaperAccount:
    if STATE_PATH.exists():
        raw = json.loads(STATE_PATH.read_text(encoding="utf-8"))
        return PaperAccount(cash=raw["cash"], positions=raw.get("positions", {}), fee_rate=fee_rate)
    return PaperAccount(cash=initial_cash, fee_rate=fee_rate)


def save_account(account: PaperAccount):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps({"cash": account.cash, "positions": account.positions}, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    cfg = load_config()
    prices = build_price_matrix(
        cfg["symbols"],
        start=cfg["start"],
        end=cfg.get("end"),
        price_col=cfg.get("price_col", "Adj Close"),
        cache_dir=ROOT / "data",
    )
    positions = etf_rotation_positions(
        prices,
        momentum_window=cfg.get("momentum_window", 63),
        defensive_asset=cfg.get("defensive_asset", "CASH"),
    )

    latest_date = str(positions.index[-1].date())
    latest_position = positions.iloc[-1]
    held = latest_position[latest_position > 0]
    target_symbol = held.index[0] if len(held) else "CASH"
    target_weight = float(held.iloc[0]) if len(held) else 0.0
    latest_prices = prices.iloc[-1].dropna().to_dict()

    account = load_account(initial_cash=cfg.get("initial_cash", 100000), fee_rate=cfg.get("fee_rate", 0.001))
    trades = account.rebalance_to_single_asset(latest_date, target_symbol, target_weight, latest_prices)
    equity = account.equity(latest_prices)

    append_trades(ROOT / "logs" / "trade_log.csv", trades)
    append_account_row(ROOT / "logs" / "account_log.csv", {
        "run_time": datetime.now().isoformat(timespec="seconds"),
        "market_date": latest_date,
        "target_symbol": target_symbol,
        "target_weight": target_weight,
        "cash": account.cash,
        "positions": json.dumps(account.positions, ensure_ascii=False),
        "equity": equity,
        "trade_count": len(trades),
    })
    save_account(account)

    print("模拟账户调仓完成")
    print(f"市场日期: {latest_date}")
    print(f"目标: {target_symbol} / {target_weight:.0%}")
    print(f"交易笔数: {len(trades)}")
    print(f"现金: {account.cash:.2f}")
    print(f"权益: {equity:.2f}")
    print(f"持仓: {account.positions}")


if __name__ == "__main__":
    main()

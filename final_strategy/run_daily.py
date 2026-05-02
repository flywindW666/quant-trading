"""Final strategy daily runner.

This script is intentionally simple. It generates the latest ETF rotation signal
and appends a paper-trading style account row. It does not place real orders.
"""

from __future__ import annotations

import csv
import sys
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
COURSE_ROOT = ROOT.parent
sys.path.insert(0, str(COURSE_ROOT / "code"))

from data import build_price_matrix
from rotation import etf_rotation_positions


def load_config():
    with open(ROOT / "config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def append_csv(path: Path, row: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(row.keys()))
        if not exists:
            writer.writeheader()
        writer.writerow(row)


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

    latest_date = positions.index[-1]
    latest_position = positions.iloc[-1]
    held = latest_position[latest_position > 0]
    holding = held.index[0] if len(held) else "CASH"
    weight = float(held.iloc[0]) if len(held) else 0.0

    row = {
        "run_time": datetime.now().isoformat(timespec="seconds"),
        "market_date": str(latest_date.date()),
        "strategy": "monthly_etf_rotation",
        "holding": holding,
        "target_weight": weight,
        "note": "paper signal only; no real order sent",
    }

    append_csv(ROOT / "logs" / "daily_signal_log.csv", row)

    print("每日策略信号")
    print(f"市场日期: {row['market_date']}")
    print(f"目标持仓: {holding}")
    print(f"目标权重: {weight:.0%}")
    print("说明: 仅记录模拟信号，不发送真实订单")


if __name__ == "__main__":
    main()

"""Simple paper trading account for low-frequency strategy education.

This is not a broker adapter. It only simulates target-position rebalancing
with close/open prices supplied by your data pipeline.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import csv
import math
from typing import Dict, List


@dataclass
class Trade:
    date: str
    symbol: str
    action: str
    price: float
    shares: int
    notional: float
    fee: float


@dataclass
class PaperAccount:
    cash: float = 100000.0
    positions: Dict[str, int] = field(default_factory=dict)
    fee_rate: float = 0.001

    def position_value(self, prices: Dict[str, float]) -> float:
        total = 0.0
        for symbol, shares in self.positions.items():
            total += shares * prices.get(symbol, 0.0)
        return total

    def equity(self, prices: Dict[str, float]) -> float:
        return self.cash + self.position_value(prices)

    def rebalance_to_single_asset(self, date: str, target_symbol: str, target_weight: float, prices: Dict[str, float]) -> List[Trade]:
        """Rebalance account to one target asset plus cash.

        target_symbol can be "CASH". Shares are integer-rounded down.
        """
        trades: List[Trade] = []

        # 1. Sell all non-target positions first.
        for symbol, shares in list(self.positions.items()):
            if shares <= 0:
                continue
            if symbol == target_symbol:
                continue
            price = prices[symbol]
            notional = shares * price
            fee = notional * self.fee_rate
            self.cash += notional - fee
            self.positions[symbol] = 0
            trades.append(Trade(date, symbol, "SELL", price, shares, notional, fee))

        if target_symbol == "CASH" or target_weight <= 0:
            # Sell target too if moving to cash.
            if target_symbol == "CASH":
                for symbol, shares in list(self.positions.items()):
                    if shares <= 0:
                        continue
                    price = prices[symbol]
                    notional = shares * price
                    fee = notional * self.fee_rate
                    self.cash += notional - fee
                    self.positions[symbol] = 0
                    trades.append(Trade(date, symbol, "SELL", price, shares, notional, fee))
            return trades

        # 2. Adjust target to desired value.
        total_equity = self.equity(prices)
        target_value = total_equity * target_weight
        price = prices[target_symbol]
        current_shares = self.positions.get(target_symbol, 0)
        current_value = current_shares * price
        diff_value = target_value - current_value

        if abs(diff_value) < price:
            return trades

        if diff_value > 0:
            # Buy, accounting for fees.
            affordable_shares = math.floor(self.cash / (price * (1 + self.fee_rate)))
            desired_shares = math.floor(diff_value / (price * (1 + self.fee_rate)))
            shares = max(0, min(affordable_shares, desired_shares))
            if shares > 0:
                notional = shares * price
                fee = notional * self.fee_rate
                self.cash -= notional + fee
                self.positions[target_symbol] = current_shares + shares
                trades.append(Trade(date, target_symbol, "BUY", price, shares, notional, fee))
        else:
            shares = min(current_shares, math.floor(abs(diff_value) / price))
            if shares > 0:
                notional = shares * price
                fee = notional * self.fee_rate
                self.cash += notional - fee
                self.positions[target_symbol] = current_shares - shares
                trades.append(Trade(date, target_symbol, "SELL", price, shares, notional, fee))

        return trades


def append_trades(path: str | Path, trades: List[Trade]):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(Trade.__annotations__.keys()))
        if not exists:
            writer.writeheader()
        for trade in trades:
            writer.writerow(trade.__dict__)


def append_account_row(path: str | Path, row: dict):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(row.keys()))
        if not exists:
            writer.writeheader()
        writer.writerow(row)

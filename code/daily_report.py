"""Generate a simple markdown daily report for the paper strategy."""

from __future__ import annotations

from pathlib import Path
import json

import pandas as pd


def generate_daily_report(strategy_dir: str | Path = "final_strategy") -> Path:
    strategy_dir = Path(strategy_dir)
    logs = strategy_dir / "logs"
    reports = strategy_dir / "reports"
    reports.mkdir(parents=True, exist_ok=True)

    signal_path = logs / "daily_signal_log.csv"
    account_path = logs / "account_log.csv"
    trade_path = logs / "trade_log.csv"
    state_path = logs / "paper_account_state.json"

    lines = ["# 模拟盘日报", ""]

    if signal_path.exists():
        signal = pd.read_csv(signal_path).tail(1).iloc[0].to_dict()
        lines += ["## 最新信号", ""]
        for k, v in signal.items():
            lines.append(f"- {k}: {v}")
        lines.append("")
    else:
        lines += ["## 最新信号", "", "暂无信号日志。", ""]

    if account_path.exists():
        account = pd.read_csv(account_path).tail(1).iloc[0].to_dict()
        lines += ["## 账户状态", ""]
        for k, v in account.items():
            lines.append(f"- {k}: {v}")
        lines.append("")
    else:
        lines += ["## 账户状态", "", "暂无账户日志。", ""]

    if trade_path.exists():
        trades = pd.read_csv(trade_path).tail(10)
        lines += ["## 最近交易", "", trades.to_markdown(index=False), ""]
    else:
        lines += ["## 最近交易", "", "暂无交易记录。", ""]

    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
        lines += ["## 状态文件", "", "```json", json.dumps(state, ensure_ascii=False, indent=2), "```", ""]

    lines += [
        "## 风险提醒",
        "",
        "- 这是模拟盘日报，不代表真实成交。",
        "- 如果信号、账户和交易日志不一致，应先停止模拟并排查。",
        "- 实盘前必须通过 `docs/live-trading-checklist.md`。",
        "",
    ]

    out = reports / "daily_report.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


if __name__ == "__main__":
    path = generate_daily_report()
    print(f"Report written: {path}")

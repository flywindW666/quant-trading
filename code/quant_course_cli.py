"""Small CLI for running course demos.

Usage:
    python code/quant_course_cli.py list
    python code/quant_course_cli.py run week01
    python code/quant_course_cli.py run daily
"""

from __future__ import annotations

import argparse
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

COMMANDS = {
    "week01": ROOT / "code" / "week01_starter.py",
    "week04": ROOT / "code" / "week04_ma_backtest_demo.py",
    "week07": ROOT / "code" / "week07_etf_rotation_demo.py",
    "week07-cn": ROOT / "code" / "week07_cn_etf_rotation_demo.py",
    "week09": ROOT / "code" / "week09_rotation_with_risk_demo.py",
    "daily": ROOT / "final_strategy" / "run_daily.py",
    "paper": ROOT / "final_strategy" / "run_paper_rebalance.py",
    "report": ROOT / "final_strategy" / "generate_report.py",
}


def list_commands():
    print("Available commands:")
    for name, path in COMMANDS.items():
        print(f"  {name:10s} -> {path.relative_to(ROOT)}")


def run_command(name: str):
    if name not in COMMANDS:
        raise SystemExit(f"Unknown command: {name}. Run `list` first.")
    runpy.run_path(str(COMMANDS[name]), run_name="__main__")


def main():
    parser = argparse.ArgumentParser(description="Quant course helper CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    run_parser = sub.add_parser("run")
    run_parser.add_argument("name")
    args = parser.parse_args()

    if args.cmd == "list":
        list_commands()
    elif args.cmd == "run":
        run_command(args.name)


if __name__ == "__main__":
    main()

"""Week 11 solution: call paper rebalance runner."""

from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
runpy.run_path(str(ROOT / "final_strategy" / "run_paper_rebalance.py"), run_name="__main__")

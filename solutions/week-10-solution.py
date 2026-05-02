"""Week 10 solution: call final daily runner."""

from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
runpy.run_path(str(ROOT / "final_strategy" / "run_daily.py"), run_name="__main__")

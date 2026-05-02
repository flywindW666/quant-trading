from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
COURSE_ROOT = ROOT.parent
sys.path.insert(0, str(COURSE_ROOT / "code"))

from daily_report import generate_daily_report

if __name__ == "__main__":
    print(generate_daily_report(ROOT))

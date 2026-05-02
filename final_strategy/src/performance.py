from pathlib import Path
import sys

COURSE_CODE = Path(__file__).resolve().parents[2] / "code"
sys.path.insert(0, str(COURSE_CODE))

from performance import *  # noqa: F401,F403

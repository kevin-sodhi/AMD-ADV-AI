import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent


def gate_a_correctness():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/test_normalize.py", "-q"], cwd=REPO_ROOT
    )
    return result.returncode == 0


def gate_b_quality_budget():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/test_perf.py", "-q"], cwd=REPO_ROOT
    )
    return result.returncode == 0


if __name__ == "__main__":
    a = gate_a_correctness()
    b = gate_b_quality_budget()
    print(f"gate A (correctness):        {'PASS' if a else 'FAIL'}")
    print(f"gate B (performance budget): {'PASS' if b else 'FAIL'}")
    raise SystemExit(0 if a and b else 1)

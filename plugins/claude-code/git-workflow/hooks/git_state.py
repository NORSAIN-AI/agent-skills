import subprocess
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import GIT

_DIFF_MAX_BYTES = 8000


def fetch_and_status(cwd):
    """Run git fetch --prune then return porcelain v2 status. Returns None outside git repo."""
    try:
        subprocess.run(
            [*GIT, "fetch", "--prune"],
            cwd=cwd, capture_output=True, timeout=20
        )
        return get_status(cwd)
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        return None


def get_status(cwd):
    """Return git status --porcelain=v2 --branch output, or None outside git repo."""
    try:
        r = subprocess.run(
            [*GIT, "status", "--porcelain=v2", "--branch"],
            cwd=cwd, capture_output=True, text=True, timeout=10
        )
        return r.stdout.strip() if r.returncode == 0 else None
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        return None


def capture_baseline(cwd):
    """Return current HEAD SHA, or None outside git repo / no commits."""
    try:
        r = subprocess.run(
            [*GIT, "rev-parse", "HEAD"],
            cwd=cwd, capture_output=True, text=True, timeout=5
        )
        return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        return None


def get_turn_diff(cwd, baseline_sha):
    """Return (commit_log, file_diff) since baseline_sha. Caps diff at _DIFF_MAX_BYTES."""
    try:
        log_r = subprocess.run(
            [*GIT, "log", f"{baseline_sha}..HEAD", "--oneline"],
            cwd=cwd, capture_output=True, text=True, timeout=10
        )
        diff_r = subprocess.run(
            [*GIT, "diff", baseline_sha],
            cwd=cwd, capture_output=True, text=True, timeout=15
        )
        log = log_r.stdout.strip() if log_r.returncode == 0 else ""
        diff = diff_r.stdout.strip() if diff_r.returncode == 0 else ""
        if len(diff) > _DIFF_MAX_BYTES:
            diff = diff[:_DIFF_MAX_BYTES] + f"\n... [truncated at {_DIFF_MAX_BYTES} bytes]"
        return log, diff
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        return "", ""

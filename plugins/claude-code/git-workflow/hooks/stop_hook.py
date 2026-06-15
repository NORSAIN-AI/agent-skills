#!/usr/bin/env python3
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import is_git_repo, GIT
from git_state import get_turn_diff, capture_baseline
from state import with_locked_state

payload = json.loads(sys.stdin.read())
session_id = payload.get("session_id", "unknown")

if payload.get("stop_hook_active", False):
    sys.exit(0)

state = {}
with_locked_state(session_id, lambda s: state.update(s))

cwd = state.get("cwd")
baseline_sha = state.get("baseline_sha")

if not cwd or not baseline_sha or not os.path.isdir(cwd) or not is_git_repo(cwd):
    sys.exit(0)

commit_log, file_diff = get_turn_diff(cwd, baseline_sha)

new_baseline = capture_baseline(cwd)
if new_baseline:
    with_locked_state(session_id, lambda s: s.update({"baseline_sha": new_baseline}))

# Check for uncommitted changes (dirty working tree) separately.
# git diff baseline_sha includes committed changes — not what we want for blocking.
try:
    dirty_r = subprocess.run(
        [*GIT, "status", "--porcelain"],
        cwd=cwd, capture_output=True, text=True, timeout=10
    )
    dirty = dirty_r.stdout.strip() if dirty_r.returncode == 0 else ""
except Exception:
    dirty = ""

if not commit_log and not file_diff and not dirty:
    sys.exit(0)

parts = []
if commit_log:
    parts.append(f"New commits this turn:\n{commit_log}")
if file_diff:
    parts.append(f"Diff:\n```diff\n{file_diff}\n```")
if dirty:
    parts.append(f"Uncommitted changes:\n{dirty}")

print("\n\n".join(parts), file=sys.stderr)

# Only block on uncommitted changes (dirty working tree).
# Intentional commits are informational — let them pass.
if dirty:
    sys.exit(2)
sys.exit(0)

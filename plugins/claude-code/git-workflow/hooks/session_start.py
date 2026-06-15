#!/usr/bin/env python3
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import is_git_repo, emit_context
from git_state import fetch_and_status

payload = json.loads(sys.stdin.read())
cwd = payload.get("cwd", ".")

if not os.path.isdir(cwd) or not is_git_repo(cwd):
    sys.exit(0)

skip_fetch = os.environ.get("GIT_WORKFLOW_SKIP_FETCH", "0") == "1"
if skip_fetch:
    from git_state import get_status
    status = get_status(cwd)
else:
    status = fetch_and_status(cwd)

if not status:
    sys.exit(0)

emit_context("SessionStart", f"## Git State (session start)\n\n```\n{status}\n```")
sys.exit(0)

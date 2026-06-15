#!/usr/bin/env python3
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import is_git_repo, emit_context
from git_state import get_status, capture_baseline
from state import with_locked_state

payload = json.loads(sys.stdin.read())
session_id = payload.get("session_id", "unknown")
cwd = payload.get("cwd", ".")

if not os.path.isdir(cwd) or not is_git_repo(cwd):
    sys.exit(0)

baseline = capture_baseline(cwd)
status = get_status(cwd)

def update(s):
    if baseline:
        s["baseline_sha"] = baseline
    s["cwd"] = cwd

with_locked_state(session_id, update)

if status:
    emit_context("UserPromptSubmit", f"## Current Git State\n\n```\n{status}\n```")

sys.exit(0)

#!/usr/bin/env python3
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _base import is_git_repo, emit_context
from git_state import get_status

payload = json.loads(sys.stdin.read())
cwd = payload.get("cwd", ".")

if not os.path.isdir(cwd) or not is_git_repo(cwd):
    sys.exit(0)

status = get_status(cwd)
if status:
    emit_context("PostToolUse", f"## Updated Git State\n\n```\n{status}\n```")

sys.exit(0)

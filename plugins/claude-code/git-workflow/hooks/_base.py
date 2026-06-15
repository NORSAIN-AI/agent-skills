import json
import os
import sys

GIT = ["git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null"]


def is_git_repo(cwd):
    import subprocess
    r = subprocess.run(
        [*GIT, "rev-parse", "--git-dir"],
        cwd=cwd, capture_output=True, timeout=5
    )
    return r.returncode == 0


def emit_context(event_name, text):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": event_name,
            "additionalContext": text,
        }
    }), flush=True)

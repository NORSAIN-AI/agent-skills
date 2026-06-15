import fcntl
import json
import os
import re

_DEFAULT_STATE_DIR = os.path.expanduser("~/.claude/git-workflow")


def _state_dir():
    return os.environ.get("GIT_WORKFLOW_STATE_DIR", _DEFAULT_STATE_DIR)


def _sanitize(key):
    return re.sub(r"[^A-Za-z0-9._-]", "_", str(key))[:128]


def get_state_path(session_id):
    key = os.environ.get("CLAUDE_CODE_REMOTE_SESSION_ID") or session_id
    return os.path.join(_state_dir(), f"state_{_sanitize(key)}.json")


def with_locked_state(session_id, callback):
    path = get_state_path(session_id)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    lock_path = path + ".lock"

    lock_fd = None
    try:
        lock_fd = os.open(lock_path, os.O_RDWR | os.O_CREAT)
        fcntl.flock(lock_fd, fcntl.LOCK_EX)

        try:
            state = json.loads(open(path).read()) if os.path.exists(path) else {}
        except (json.JSONDecodeError, IOError):
            state = {}

        result = callback(state)

        with open(path, "w") as f:
            json.dump(state, f)

        return result
    finally:
        if lock_fd is not None:
            try:
                fcntl.flock(lock_fd, fcntl.LOCK_UN)
                os.close(lock_fd)
            except OSError:
                pass

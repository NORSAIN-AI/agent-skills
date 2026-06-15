import json
import os
import sys
import threading
import time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "hooks"))

import pytest
from state import with_locked_state, get_state_path


@pytest.fixture(autouse=True)
def isolate_state_dir(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_WORKFLOW_STATE_DIR", str(tmp_path))
    monkeypatch.delenv("CLAUDE_CODE_REMOTE_SESSION_ID", raising=False)


def test_creates_state_file_on_first_write():
    def cb(s):
        s["key"] = "value"
    with_locked_state("session-1", cb)
    path = get_state_path("session-1")
    assert os.path.exists(path)
    assert json.loads(open(path).read())["key"] == "value"


def test_reads_existing_state():
    def write(s):
        s["x"] = 42
    with_locked_state("session-2", write)

    result = {}
    def read(s):
        result.update(s)
    with_locked_state("session-2", read)
    assert result["x"] == 42


def test_callback_return_value_propagated():
    def cb(s):
        return "returned"
    result = with_locked_state("session-3", cb)
    assert result == "returned"


def test_concurrent_writes_are_safe():
    errors = []
    def worker(i):
        try:
            def cb(s):
                time.sleep(0.01)
                s[f"key_{i}"] = i
            with_locked_state("session-concurrent", cb)
        except Exception as e:
            errors.append(e)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert errors == []
    result = {}
    with_locked_state("session-concurrent", lambda s: result.update(s))
    assert result == {f"key_{i}": i for i in range(5)}


def test_remote_session_id_takes_precedence(monkeypatch):
    monkeypatch.setenv("CLAUDE_CODE_REMOTE_SESSION_ID", "remote-stable-id")
    path = get_state_path("local-volatile-id")
    assert "remote-stable-id" in path
    assert "local-volatile-id" not in path

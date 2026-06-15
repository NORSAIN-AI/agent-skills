import json
import os
import subprocess
import sys

import pytest

HOOKS_DIR = os.path.join(os.path.dirname(__file__), "..", "hooks")


def run_hook(script_name, payload, env_extra=None, tmp_state_dir=None):
    env = os.environ.copy()
    env.pop("CLAUDE_CODE_REMOTE_SESSION_ID", None)
    if tmp_state_dir:
        env["GIT_WORKFLOW_STATE_DIR"] = str(tmp_state_dir)
    if env_extra:
        env.update(env_extra)
    r = subprocess.run(
        [sys.executable, os.path.join(HOOKS_DIR, script_name)],
        input=json.dumps(payload),
        capture_output=True, text=True, env=env, timeout=30
    )
    return r


def test_session_start_emits_context_in_git_repo(tmp_git_repo):
    payload = {"hook_event_name": "SessionStart", "session_id": "s1", "cwd": str(tmp_git_repo)}
    r = run_hook("session_start.py", payload)
    assert r.returncode == 0
    out = json.loads(r.stdout)
    assert "additionalContext" in out["hookSpecificOutput"]
    assert "# branch.head" in out["hookSpecificOutput"]["additionalContext"]


def test_session_start_exits_silently_outside_repo(tmp_path):
    payload = {"hook_event_name": "SessionStart", "session_id": "s2", "cwd": str(tmp_path)}
    r = run_hook("session_start.py", payload)
    assert r.returncode == 0
    assert r.stdout.strip() == ""


def test_user_prompt_submit_captures_baseline(tmp_git_repo, tmp_path):
    payload = {"hook_event_name": "UserPromptSubmit", "session_id": "ups1", "cwd": str(tmp_git_repo)}
    r = run_hook("user_prompt_submit.py", payload, tmp_state_dir=tmp_path)
    assert r.returncode == 0
    state_files = list(tmp_path.glob("state_*.json"))
    assert len(state_files) == 1
    state = json.loads(state_files[0].read_text())
    assert "baseline_sha" in state
    assert len(state["baseline_sha"]) == 40


def test_user_prompt_submit_emits_status_context(tmp_git_repo, tmp_path):
    payload = {"hook_event_name": "UserPromptSubmit", "session_id": "ups2", "cwd": str(tmp_git_repo)}
    r = run_hook("user_prompt_submit.py", payload, tmp_state_dir=tmp_path)
    assert r.returncode == 0
    out = json.loads(r.stdout)
    assert "# branch.head" in out["hookSpecificOutput"]["additionalContext"]


def test_post_tool_use_emits_updated_status(tmp_git_repo):
    payload = {
        "hook_event_name": "PostToolUse",
        "session_id": "ptu1",
        "cwd": str(tmp_git_repo),
        "tool_name": "Bash",
        "tool_input": {"command": "git commit -m 'test'"},
        "tool_response": {"stdout": "", "stderr": ""},
    }
    r = run_hook("post_tool_use.py", payload)
    assert r.returncode == 0
    out = json.loads(r.stdout)
    assert "# branch.head" in out["hookSpecificOutput"]["additionalContext"]


def test_stop_hook_exits_silently_when_stop_hook_active(tmp_git_repo, tmp_path):
    payload = {
        "hook_event_name": "Stop",
        "session_id": "stop1",
        "cwd": str(tmp_git_repo),
        "stop_hook_active": True,
    }
    r = run_hook("stop_hook.py", payload, tmp_state_dir=tmp_path)
    assert r.returncode == 0
    assert r.stderr.strip() == ""


def test_stop_hook_exits_silently_when_no_baseline(tmp_git_repo, tmp_path):
    payload = {
        "hook_event_name": "Stop",
        "session_id": "stop2",
        "cwd": str(tmp_git_repo),
        "stop_hook_active": False,
    }
    r = run_hook("stop_hook.py", payload, tmp_state_dir=tmp_path)
    assert r.returncode == 0
    assert r.stderr.strip() == ""


def test_stop_hook_reports_but_passes_on_new_commit(tmp_git_repo, tmp_path):
    """A new commit leaves a clean tree: the hook reports it to the transcript
    but must not block stopping. Only an uncommitted (dirty) tree blocks."""
    import subprocess as sp
    baseline = sp.run(
        ["git", "rev-parse", "HEAD"], cwd=str(tmp_git_repo),
        capture_output=True, text=True
    ).stdout.strip()

    state_path = tmp_path / "state_stop3.json"
    state_path.write_text(json.dumps({"baseline_sha": baseline, "cwd": str(tmp_git_repo)}))

    (tmp_git_repo / "new.txt").write_text("added by claude")
    sp.run(["git", "-C", str(tmp_git_repo), "add", "."], check=True, capture_output=True)
    sp.run(["git", "-C", str(tmp_git_repo), "commit", "-m", "claude change"], check=True, capture_output=True)

    payload = {
        "hook_event_name": "Stop",
        "session_id": "stop3",
        "cwd": str(tmp_git_repo),
        "stop_hook_active": False,
    }
    r = run_hook("stop_hook.py", payload, tmp_state_dir=tmp_path)
    assert r.returncode == 0
    assert "claude change" in r.stderr or "new.txt" in r.stderr


def test_stop_hook_blocks_on_uncommitted_changes(tmp_git_repo, tmp_path):
    """An uncommitted (dirty) working tree blocks stopping with exit code 2."""
    import subprocess as sp
    baseline = sp.run(
        ["git", "rev-parse", "HEAD"], cwd=str(tmp_git_repo),
        capture_output=True, text=True
    ).stdout.strip()

    state_path = tmp_path / "state_stop4.json"
    state_path.write_text(json.dumps({"baseline_sha": baseline, "cwd": str(tmp_git_repo)}))

    (tmp_git_repo / "dirty.txt").write_text("uncommitted work")

    payload = {
        "hook_event_name": "Stop",
        "session_id": "stop4",
        "cwd": str(tmp_git_repo),
        "stop_hook_active": False,
    }
    r = run_hook("stop_hook.py", payload, tmp_state_dir=tmp_path)
    assert r.returncode == 2
    assert "dirty.txt" in r.stderr

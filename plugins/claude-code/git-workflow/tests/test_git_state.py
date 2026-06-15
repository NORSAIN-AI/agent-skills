import subprocess
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "hooks"))

from git_state import fetch_and_status, get_status, capture_baseline, get_turn_diff


def test_get_status_returns_porcelain_v2(tmp_git_repo):
    output = get_status(str(tmp_git_repo))
    assert output is not None
    assert "# branch.head" in output


def test_get_status_shows_modified_file(tmp_git_repo):
    (tmp_git_repo / "README.md").write_text("changed")
    output = get_status(str(tmp_git_repo))
    assert "README.md" in output


def test_get_status_returns_none_outside_repo(tmp_path):
    output = get_status(str(tmp_path))
    assert output is None


def test_capture_baseline_returns_head_sha(tmp_git_repo):
    sha = capture_baseline(str(tmp_git_repo))
    assert sha is not None
    assert len(sha) == 40


def test_capture_baseline_returns_none_outside_repo(tmp_path):
    sha = capture_baseline(str(tmp_path))
    assert sha is None


def test_get_turn_diff_empty_when_no_new_commits(tmp_git_repo):
    sha = capture_baseline(str(tmp_git_repo))
    log, diff = get_turn_diff(str(tmp_git_repo), sha)
    assert log == ""
    assert diff == ""


def test_get_turn_diff_shows_new_commit(tmp_git_repo):
    sha = capture_baseline(str(tmp_git_repo))
    (tmp_git_repo / "new.txt").write_text("new content")
    subprocess.run(["git", "-C", str(tmp_git_repo), "add", "."], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(tmp_git_repo), "commit", "-m", "add new.txt"], check=True, capture_output=True)
    log, diff = get_turn_diff(str(tmp_git_repo), sha)
    assert "add new.txt" in log
    assert "new.txt" in diff


def test_get_turn_diff_shows_uncommitted_changes(tmp_git_repo):
    sha = capture_baseline(str(tmp_git_repo))
    (tmp_git_repo / "README.md").write_text("modified but not committed")
    log, diff = get_turn_diff(str(tmp_git_repo), sha)
    assert "modified but not committed" in diff

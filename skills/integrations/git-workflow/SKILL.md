---
name: git-workflow
description: >
  Guide git operations using automatically-injected porcelain state. Use when the
  operator requests commit, push, branch, PR, merge, branch cleanup, or git status.
  Use when starting work that will involve git and injected context is available.
  Integrates with using-norsain-github-app for NORSAIN-AI repositories.
  Don't use for general programming questions unrelated to git, or when no git
  repository is present and git operations are not required.
license: MIT
compatibility: |
  Requires Claude Code with git-workflow plugin hooks installed. Network optional
  (set GIT_WORKFLOW_SKIP_FETCH=1 for offline). External tools: git, gh for PR flows.
metadata:
  version: "0.1.0"
  status: active
  lifecycle_phase: reuse
  category: integrations
  last_tested: 2026-06-02
  eval_score: "0.00"
  security_status: pending-initial-review
  owners: henrik
  cost_profile: low
  dependencies:
    - using-norsain-github-app
  primary_sources:
    - "https://git-scm.com/docs/git-status#_porcelain_format_version_2"
---

# Git Workflow Procedure

Guide git operations using porcelain v2 status injected by the Claude Code git-workflow plugin hooks. Reduces redundant `git status` tool calls when hooks are active.

## Reading Injected Git State

At the start of every turn, the git-workflow plugin hooks inject git state as a
`<system-reminder>` block. Read it before issuing any git tool calls.

The injected format is `git status --porcelain=v2 --branch`. Key lines:

| Line prefix | Meaning |
|-------------|---------|
| `# branch.head <name>` | Current branch name |
| `# branch.upstream <remote/branch>` | Tracking branch |
| `# branch.ab +N -N` | Commits ahead / behind remote |
| `1 XY ...` | Tracked file with staged (X) and unstaged (Y) status |
| `? <path>` | Untracked file |

If no git state is in the system-reminder, run `git status --porcelain=v2 --branch` once
to get current state.

## Step 1: Check Branch State

1.  Parse `# branch.ab` from injected status.
2.  Apply: `+0 -0` in sync; `+N -0` ahead (ready to push); `+0 -N` behind (pull first); `+N -N` diverged (rebase or merge).
3.  If on `main` or `master` with uncommitted changes, halt and create a feature branch before committing.

## Step 2: Apply Branch Naming

1.  Use Conventional Commits prefixes: `feat/`, `fix/`, `docs/`, `chore/`, `refactor/`, `test/`, `security/`.
2.  Use kebab-case (e.g. `feat/add-login-flow`).
3.  Under a speckit plan, use sequential numbering: `###-slug`.

## Step 3: Compose Commit Messages

1.  Follow Conventional Commits. Approved types: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `perf`, `ci`, `security`.
2.  Omit emojis and trailing periods. Body explains WHY when non-obvious.
3.  Include Co-Authored-By trailer when using Claude Code attribution.

## Step 4: NORSAIN App Push

For any repository under the `@NORSAIN-AI` GitHub organization:

1.  Invoke `using-norsain-github-app` before push, PR creation, merge, or any write attributed to the NORSAIN AI bot.
2.  Activate when `git remote -v` shows `github.com/NORSAIN-AI/` or the operator requests app attribution.

## Step 5: PR Creation

1.  Use `gh pr create` with the App token (see `using-norsain-github-app`).
2.  PR body MUST include Summary (2-3 bullets) and Test Plan (checkbox list).

## Step 6: Merge and Cleanup

After PR merge:

1.  `git checkout main && git pull`
2.  `git branch -d <feature-branch>` (local)
3.  Run `/commit-commands:clean_gone` to sweep remaining `[gone]` branches

## Step 7: Post-Turn Diff

When the Stop hook fires with a git diff in the rewake message:

1.  Read the diff summary.
2.  Confirm changes match intent.
3.  Flag unintended modifications before proceeding.

## Kill Switches

| Variable | Effect |
|----------|--------|
| `GIT_WORKFLOW_SKIP_FETCH=1` | Skip `git fetch` in SessionStart (offline / slow network) |
| `GIT_WORKFLOW_STATE_DIR=<path>` | Override state file directory (default `~/.claude/git-workflow/`) |

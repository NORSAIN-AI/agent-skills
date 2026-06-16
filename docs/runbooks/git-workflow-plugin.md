# git-workflow Claude Code plugin

**Skill source (authoritative):** `skills/integrations/git-workflow/SKILL.md`  
**Plugin pack:** `plugins/claude-code/git-workflow/`  
**ADR:** `management/overview/decisions/adr-0003-git-workflow-consolidation.md`

## What it does

- **SessionStart:** `git fetch --prune` + inject `git status --porcelain=v2 --branch`
- **UserPromptSubmit:** fresh status + HEAD SHA baseline
- **PostToolUse** (git commit/push): re-inject status
- **Stop (asyncRewake):** diff against turn baseline and rewake with delta

## Install (operator)

### 1. Skill symlink

```bash
ln -sfn /home/hs/workspace/work/own/claude-code-skills/skills/integrations/git-workflow \
  ~/.claude/skills/git-workflow
```

### 2. Hooks in `~/.claude/settings.json`

Point each hook command at the plugin hooks directory:

```text
/home/hs/workspace/work/own/claude-code-skills/plugins/claude-code/git-workflow/hooks/<script>.py
```

Or load via Claude Code plugin manifest at `plugins/claude-code/git-workflow/.claude-plugin/` when using plugin install.

### 3. Verify

```bash
cd /home/hs/workspace/work/own/claude-code-skills
python3 -m pytest plugins/claude-code/git-workflow/tests
```

New Claude session: confirm `<system-reminder>` contains `# branch.head`.

## Kill switches

| Variable | Effect |
|----------|--------|
| `GIT_WORKFLOW_SKIP_FETCH=1` | Skip fetch on SessionStart |
| `GIT_WORKFLOW_STATE_DIR=<path>` | Override state dir (default `~/.claude/git-workflow/`) |

## Rollback

1. Remove git-workflow hook entries from `~/.claude/settings.json`.
2. Remove `~/.claude/skills/git-workflow` symlink.
3. Optional: delete state under `~/.claude/git-workflow/`.

## Retired repo

`work/own/git-workflow-skill` is retired. Do not add new code there.

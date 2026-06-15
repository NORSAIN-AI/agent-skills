## `ROADMAP.md`

# Execution Roadmap

The ordered queue of work items for the current cleanup phase.

This file answers what is next. Done criteria live in `ACCEPTANCE.md`. Proof checks live in `VALIDATION.md`.

## Phase 1 — Repository Cleanup And Basic Skill Workflow

| ID | Task | Status | Acceptance Ref | Notes |
| --- | --- | --- | --- | --- |
| P1-001 | Inspect current repository structure and identify stale setup material. | done | AC-001 | Focus on `setup/`, root docs, skill folders, templates, indexes, and plugin references. |
| P1-002 | Update `PROJECT.md` so the repo purpose, scope, non-goals, and plugin relationship are clear. | done | AC-002 | Use plain language. Avoid inflated claims. |
| P1-003 | Update `README.md` with a short practical explanation of the repo and how to use it. | done | AC-003 | README should reflect actual repo state. |
| P1-004 | Clean up or clearly mark old `setup/` material. | done | AC-004 | Do not delete useful material without a clear reason. |
| P1-005 | Add or update a simple skill index. | done | AC-005 | Track skill name, path, status, purpose, and notes. |
| P1-006 | Add or update the skill maturity model. | done | AC-006 | Use lightweight statuses: idea, draft, review-ready, mature, deprecated. |
| P1-007 | Add or update a note explaining how mature skills may later move toward the plugin repo. | done | AC-007 | Keep packaging decisions out of this repo. |
| P1-008 | Run validation checks and summarize final repo state. | done | AC-008 | Include file tree summary, changed files, git status, and diff stat. |

### Phase 1 Gate

| Field | Value |
| --- | --- |
| Decision | Pending operator review |
| Operator | Henrik |
| Date | Pending |
| Carried follow-ups | Pending |
| Rework items | Pending |
| Notes | Phase 1 closes when the repo is understandable, current, and ready for skill development work. |

## Allowed Status Values

Use exactly one of these in the Status column:

```text
queued
in_progress
done
mocked_stub
blocked_internal
blocked_external
follow_up
abandoned
ack_stale
```

## How To Use This File

Keep each task small enough to complete and review.
Do not renumber task IDs after work starts.
Update the status when the ledger confirms the task state.
The operator decides when the phase is approved.

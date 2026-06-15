# Acceptance Criteria

The condition under which each roadmap item is considered done.

Criteria must be concrete, outcome-based, and testable. If a criterion cannot be proven, it is too weak to use.

| ID | Applies To | Criterion | Proof |
| --- | --- | --- | --- |
| AC-001 | P1-001 | Current repo structure has been inspected and stale setup material, old paths, deprecated references, inflated claims, and plugin/repo boundary issues have been listed. | `V-001`, `V-006` |
| AC-002 | P1-002 | `PROJECT.md` states the repo purpose, scope, non-goals, constraints, current phase, operator decisions, skill workflow, status model, and plugin repo relationship. | `V-002`, `V-006` |
| AC-003 | P1-003 | `README.md` explains the repo in plain language, shows the current structure, and describes the basic workflow for developing skills. | `V-002`, `V-006` |
| AC-004 | P1-004 | `setup/` no longer reads as the active project definition unless it has been reviewed and updated. Historical or stale material is clearly marked. | `V-002`, `V-006` |
| AC-005 | P1-005 | A simple skill index exists or has been updated, using only factual fields: skill name, path, status, short purpose, and notes. | `V-002`, `V-006` |
| AC-006 | P1-006 | The skill maturity model is documented with plain statuses: idea, draft, review-ready, mature, and deprecated. | `V-002`, `V-006` |
| AC-007 | P1-007 | The repo clearly explains that mature skills may later be adapted into the separate plugin repo, while plugin packaging remains outside this repo. | `V-002`, `V-006` |
| AC-008 | P1-008 | Final summary includes changed files, stale claims corrected, current workflow, remaining decisions, `git status --short`, and `git diff --stat`. | `V-003`, `V-004`, `V-005`, `V-006` |

## How To Use This File

- One acceptance ID should map to one roadmap item.
- The Proof column should reference checks in `VALIDATION.md`.
- Do not mark an item done unless the proof has been shown.
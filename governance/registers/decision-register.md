---
diataxis: reference
doc-type: register
---

# Decision Register

All Architecture Decision Records (ADRs) for the agent-skills repository, maintained under `governance/records/decisions/`.

New ADRs are numbered sequentially. The owner (Henrik) is the final approver for all ADRs. AI agents may author ADR drafts but must not self-approve them.

## Register

| ID | Title | Status | Date | Supersedes | Related |
|----|-------|--------|------|------------|---------|
| [ADR-001](../records/decisions/ADR-001-skill-metadata-schema.md) | Skill metadata schema | Accepted | 2026-05-26 | — | ADR-003 |
| [ADR-002](../records/decisions/ADR-002-evals-architecture.md) | Evals architecture | Accepted | 2026-05-26 | — | ADR-003, ADR-004 |
| [ADR-003](../records/decisions/ADR-003-skill-authoring-standard.md) | Skill authoring standard | Accepted | 2026-05-28 | — | ADR-001, ADR-005 |
| [ADR-004](../records/decisions/ADR-004-skill-review-standard.md) | Skill review standard | Accepted | 2026-05-28 | — | ADR-001, ADR-003, ADR-005 |
| [ADR-005](../records/decisions/ADR-005-skill-lifecycle-standard.md) | Skill lifecycle standard | Accepted | 2026-05-28 | setup/04-SKILL-LIFECYCLE.md v1.1 | ADR-001, ADR-002, ADR-003, ADR-004 |

## Maintenance rules

- Add a row here whenever a new ADR is accepted.
- Update the Status column when an ADR is superseded or deprecated.
- ADR IDs are never reused. Superseded ADRs retain their row with `Superseded by ADR-NNN` in the Status column.
- Next available ID: **ADR-006**

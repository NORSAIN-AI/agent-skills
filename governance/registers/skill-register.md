---
diataxis: reference
doc-type: register-pointer
---

# Skill Register

**Source of truth:** [`skills/INDEX.md`](../../skills/INDEX.md)

The live skill registry is maintained at `skills/INDEX.md`. It is updated as part of Phase 5 (Version & Package) of the skill lifecycle defined in [ADR-005](../records/decisions/ADR-005-skill-lifecycle-standard.md).

This file is a governance pointer — it records that the register exists, where it lives, and who is responsible for maintaining it.

| Property | Value |
|----------|-------|
| Register path | `skills/INDEX.md` |
| Update trigger | Phase 5 (Version & Package) gate |
| Owner | Henrik |
| Format | Markdown table with columns: Name, Category, Path, Version, Status, Phase, Last tested, Eval score |

## Maintenance rules

- A skill must be registered in `skills/INDEX.md` before its PR is merged (Phase 5 gate).
- A skill's row must be updated whenever `metadata.version`, `metadata.status`, `metadata.lifecycle_phase`, `metadata.eval_score`, or `metadata.last_tested` changes.
- Retired skills remain in the register with `status: deprecated` until archival is complete.

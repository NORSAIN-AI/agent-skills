# Skill Registry

**Repository:** NORSAIN-AI/agent-skills
**Last updated:** 2026-05-28
**Status:** Active

This index is the single discovery point for every skill in the repository. It is updated as part of Phase 5 (Version & Package) of the lifecycle per [ADR-005](../governance/records/decisions/ADR-005-skill-lifecycle-standard.md). The governance pointer for this register is at [`../governance/registers/skill-register.md`](../governance/registers/skill-register.md).

## Categories

| Category | Path | Purpose | Skill count |
|----------|------|---------|-------------|
| Core | `skills/core/` | Cross-cutting meta-skills (skill creation, gap analysis, decision records) | 1 |
| Tools | `skills/tools/` | Concrete tool wrappers and integrations | 0 |
| Prompts | `skills/prompts/` | Reusable prompt templates and architecting helpers | 0 |
| Integrations | `skills/integrations/` | Skills that bridge into external systems (GitHub, MCP, cloud APIs) | 0 |

## How to register a new skill

1. Follow phases 1–4 of [ADR-005](../governance/records/decisions/ADR-005-skill-lifecycle-standard.md).
2. Place the skill at `skills/<category>/<skill-name>/SKILL.md`.
3. Add a row to the table below.
4. Open a PR — lifecycle gates must pass before merge (see [`../AGENTS.md`](../AGENTS.md)).

## Registered skills

| Name | Category | Path | Version | Status | Phase | Last tested | Eval score |
|------|----------|------|---------|--------|-------|-------------|-----------|
| gap-analysis-facilitator | core | [`core/gap-analysis-facilitator/`](core/gap-analysis-facilitator/) | 0.1.0 | experimental | create | 2026-05-26 | unmeasured |

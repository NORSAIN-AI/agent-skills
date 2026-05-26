# Skill Registry

**Repository:** NORSAIN-AI/agent-skills
**Last updated:** 2026-05-26
**Status:** Bootstrap — no skills registered yet

This index is the single discovery point for every skill in the repository. It is updated as part of the **Version & Package** phase of the lifecycle (see [`../setup/04-SKILL-LIFECYCLE.md`](../setup/04-SKILL-LIFECYCLE.md), phase 5).

## Categories

| Category | Path | Purpose | Skill count |
|----------|------|---------|-------------|
| Core | `skills/core/` | Cross-cutting meta-skills (skill creation, gap analysis, decision records) | 1 |
| Tools | `skills/tools/` | Concrete tool wrappers and integrations | 0 |
| Prompts | `skills/prompts/` | Reusable prompt templates and architecting helpers | 0 |
| Integrations | `skills/integrations/` | Skills that bridge into external systems (GitHub, MCP, cloud APIs) | 0 |

## How to register a new skill

1. Follow phases 1–4 of [`../setup/04-SKILL-LIFECYCLE.md`](../setup/04-SKILL-LIFECYCLE.md).
2. Place the skill at `skills/<category>/<skill-name>/SKILL.md`.
3. Add a row to the table below.
4. Open a PR — lifecycle gates must pass before merge (see [`../AGENTS.md`](../AGENTS.md)).

## Registered skills

| Name | Category | Path | Version | Status | Phase | Last tested | Eval score |
|------|----------|------|---------|--------|-------|-------------|-----------|
| gap-analysis-facilitator | core | [`core/gap-analysis-facilitator/`](core/gap-analysis-facilitator/) | 0.1.0 | experimental | create | 2026-05-26 | unmeasured |

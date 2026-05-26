# Skill Registry

**Repository:** NORSAIN-AI/agent-skills
**Last updated:** 2026-05-26
**Status:** Bootstrap — no skills registered yet

This index is the single discovery point for every skill in the repository. It is updated as part of the **Version & Package** phase of the lifecycle (see [`../setup/04-SKILL-LIFECYCLE.md`](../setup/04-SKILL-LIFECYCLE.md), phase 5).

## Categories

| Category | Path | Purpose | Status |
|----------|------|---------|--------|
| Core | `skills/core/` | Cross-cutting meta-skills (skill creation, gap analysis, decision records) | empty |
| Tools | `skills/tools/` | Concrete tool wrappers and integrations | empty |
| Prompts | `skills/prompts/` | Reusable prompt templates and architecting helpers | empty |
| Integrations | `skills/integrations/` | Skills that bridge into external systems (GitHub, MCP, cloud APIs) | empty |

## How to register a new skill

1. Follow phases 1–4 of [`../setup/04-SKILL-LIFECYCLE.md`](../setup/04-SKILL-LIFECYCLE.md).
2. Place the skill at `skills/<category>/<skill-name>/SKILL.md`.
3. Add a row to the table below.
4. Open a PR — lifecycle gates must pass before merge (see [`../AGENTS.md`](../AGENTS.md)).

## Registered skills

_None yet. The first meta-skill will be authored after bootstrap._

---
diataxis: explanation
doc-type: component-overview
---

# Evaluations Component

**Component:** evaluations/
**HLD reference:** [HLD-AGENT-SKILLS-002](../docs/reference/HLD-agent-skills-repository.md), section 5
**Status:** Active

This directory holds repository-level evaluation fixtures: shared grader scripts, cross-skill regression suites, and test infrastructure that cannot be colocated with a single skill.

## Two-layer eval architecture

Per [ADR-002](../governance/records/decisions/ADR-002-evals-architecture.md), the repository uses two complementary eval layers:

**Per-skill evals (colocated):** Every skill ships its own `eval.yaml` and optional `redteam.yaml` at the skill root (`skills/<category>/<skill-name>/`). These are the primary gate for merge. They stay with the skill they test.

**Repository-level evals (this directory):** Cross-skill regression suites, shared grader utilities, and fixtures that span multiple skills or measure repository-wide properties (e.g., trigger-description uniqueness, metadata completeness). These live here.

## Structure (when populated)

```
evaluations/
├── graders/          # Shared deterministic grader scripts reused across skills
├── suites/           # Cross-skill regression suite definitions
└── fixtures/         # Shared test input fixtures
```

## Status

Empty at Wave 1 establishment. Populated as the first cross-skill suites are needed (expected at 5+ active skills).

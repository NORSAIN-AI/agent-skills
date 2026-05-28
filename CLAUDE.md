# Project Instructions for agent-skills

## Project Context

This repository is the **single source of truth** for all reusable AI agent skills in the NORSAIN-AI ecosystem.
It implements the complete **Agent Skill Lifecycle** (discover → create → test → govern → reuse → monitor → retire) as defined in `governance/records/decisions/ADR-005-skill-lifecycle-standard.md`.

Primary technology: Markdown (SKILL.md + docs) + optional Python. Environment: WSL2 + Git + Claude Code / Grok Build CLI agents.

The goal is ultra-lean, high-leverage, secure, and fully traceable skills that power custom agents (Orchestrator, DevSecOps Specialist, AI Security Specialist, Platform Architect, etc.) without building a traditional team.

## Operating Contract

- Always follow the Agent Skill Lifecycle defined in `governance/records/decisions/ADR-005-skill-lifecycle-standard.md` and `AGENTS.md`.
- Never create ad-hoc skills or prompts outside this repository structure.
- Before creating or modifying any skill:
  1. Run gap analysis or check existing skills in `skills/`
  2. Use `templates/SKILL.md.template` exactly
  3. Add tests, evals, and security metadata
  4. Open PR — all automated gates must pass
- Inspect existing patterns in `skills/`, `templates/`, and `~/projects/vendor/tooling/mgechev--skills-best-practices/skill/` before proposing changes.
- Keep every change strictly scoped to the requested task.
- Never declare work complete until verification commands (lint, eval, security scan) have succeeded or been explicitly skipped with documented reason.
- All significant decisions must be recorded in `governance/records/decisions/` (use writing-decision-records skill).

## Common Commands

```bash
# Validate a SKILL.md against ADR-001 schema
python3 tools/validate-skill-metadata.py --file skills/<category>/<name>/SKILL.md

# Run local lint gate before pushing
npx --yes markdownlint-cli2 "**/*.md" "#node_modules"

# Functional eval (when grader scripts exist)
cd skills/<category>/<name> && skillgrade --smoke

# Scaffold a new skill
cp templates/SKILL.md.template skills/<category>/<name>/SKILL.md

# Open PR
git checkout -b feat/<slug> && git push -u origin HEAD && gh pr create --base main
```

## Verification Commands

CI runs on every PR (`.github/workflows/lifecycle-gates.yml`): markdown lint + gitleaks. Validator and skillgrade integration are tracked follow-ups.

Before opening a PR, run locally:

- `python3 tools/validate-skill-metadata.py --file <skill>/SKILL.md` (must print SUCCESS)
- `npx --yes markdownlint-cli2 "**/*.md" "#node_modules"` (exit 0)
- Confirm `metadata.security_status` and `metadata.eval_score` reflect actual eval state, not aspirations

## Rule Index (Modular Guidance)

- Skill creation & template: `templates/SKILL.md.template`
- Skill structure rules (no README in skill dirs; only `scripts/`, `references/`, `assets/`; `eval.yaml` at skill root; third-person imperative voice in SKILL.md): `governance/records/decisions/ADR-001-skill-metadata-schema.md`
- Evals architecture (skillgrade primary, Promptfoo red-team, 0.8 threshold): `governance/records/decisions/ADR-002-evals-architecture.md`
- Skill authoring process (five-stage, failure-evidence-first): `governance/records/decisions/ADR-003-skill-authoring-standard.md`
- Skill review process (two-layer gate, APPROVE/REWORK/REJECT outcomes): `governance/records/decisions/ADR-004-skill-review-standard.md`
- Full lifecycle process (eight phases and gates): `governance/records/decisions/ADR-005-skill-lifecycle-standard.md`
- All ADRs indexed: `governance/registers/decision-register.md`
- Skill registry: `skills/INDEX.md` (governance pointer: `governance/registers/skill-register.md`)
- Cross-agent rules: `AGENTS.md` (import this in every session)
- Decision records: use `writing-decision-records` skill
- Gap analysis: use `skills/core/gap-analysis-facilitator/SKILL.md`
- Upstream authority for skill structure: `~/projects/vendor/tooling/mgechev--skills-best-practices/` (sha 979bd03)

## Maintenance Notes

Review and update `CLAUDE.md`, `AGENTS.md`, and the relevant ADR under `governance/records/decisions/` after any major change to the lifecycle, template, or governance process. `setup/04-SKILL-LIFECYCLE.md` is deprecated; do not update it.

@AGENTS.md

**Last reviewed:** 2026-05-28
**Status:** Active — all agents and human contributors must comply.
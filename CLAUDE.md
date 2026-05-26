# Project Instructions for agent-skills

## Project Context

This repository is the **single source of truth** for all reusable AI agent skills in the NORSAIN-AI ecosystem.
It implements the complete **Agent Skill Lifecycle** (discover → create → test → govern → reuse → monitor → retire) as defined in `setup/04-SKILL-LIFECYCLE.md`.

Primary technology: Markdown (SKILL.md + docs) + optional Python. Environment: WSL2 + Git + Claude Code / Grok Build CLI agents.

The goal is ultra-lean, high-leverage, secure, and fully traceable skills that power custom agents (Orchestrator, DevSecOps Specialist, AI Security Specialist, Platform Architect, etc.) without building a traditional team.

## Operating Contract

- Always follow the Agent Skill Lifecycle defined in `setup/04-SKILL-LIFECYCLE.md` and `AGENTS.md`.
- Never create ad-hoc skills or prompts outside this repository structure.
- Before creating or modifying any skill:
  1. Run gap analysis or check existing skills in `skills/`
  2. Use `templates/SKILL.md.template` exactly
  3. Add tests, evals, and security metadata
  4. Open PR — all automated gates must pass
- Inspect existing patterns in `skills/`, `templates/`, and `examples/` before proposing changes.
- Keep every change strictly scoped to the requested task.
- Never declare work complete until verification commands (lint, eval, security scan) have succeeded or been explicitly skipped with documented reason.
- All significant decisions must be recorded in `docs/decisions/` (use writing-decision-records skill).

## Common Commands

- Clone and setup: see `README.md` Quick Start
- Validate a skill: run the lifecycle gates (lint + eval + security)
- Create new skill: copy `templates/SKILL.md.template` → `skills/<category>/<name>/SKILL.md`
- Update lifecycle docs: edit files in `setup/` only via PR with owner approval

## Verification Commands

- Full skill validation (when CI is active): `git push` (triggers GitHub Actions)
- Manual checks before PR:
  - Markdown lint on all changed .md files
  - Verify SKILL.md has all required metadata fields
  - Run any Python tests in the skill folder
  - Confirm security_status and eval_score are realistic

## Rule Index (Modular Guidance)

- Skill creation & template: `templates/SKILL.md.template`
- Full lifecycle process: `setup/04-SKILL-LIFECYCLE.md`
- Cross-agent rules: `AGENTS.md` (import this in every session)
- Decision records: use `writing-decision-records` skill
- Gap analysis: use `gap-analysis-facilitator` skill

## Maintenance Notes

Review and update `CLAUDE.md`, `AGENTS.md`, and `setup/04-SKILL-LIFECYCLE.md` after any major change to the lifecycle, template, or governance process.

Import cross-agent baseline via `@AGENTS.md` when working in this repo.

**Last reviewed:** 2026-05-26  
**Status:** Active — all agents and human contributors must comply.
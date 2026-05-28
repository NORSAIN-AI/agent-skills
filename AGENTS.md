# AGENTS.md — Instructions for AI Agents using agent-skills

**Repository:** NORSAIN-AI/agent-skills  
**Purpose:** This is the single source of truth for all reusable agent skills. Every skill follows the defined lifecycle.

## Core Rules for All Agents

1. **Never create ad-hoc skills** — always use this repository and the SKILL.md template.
2. **Follow the lifecycle strictly** — discover → create → test → govern → reuse → monitor → retire.
3. **Every skill must have:**
   - `SKILL.md` in `skills/<category>/<skill-name>/`
   - Tests and evals
   - Security status
   - Version and metadata
4. **Before creating a new skill:**
   - Run gap analysis (use `gap-analysis-facilitator`)
   - Check if similar skill already exists in `skills/`
   - Propose via issue or PR with clear justification
5. **Before merging any skill:**
   - All automated gates must pass (lint, eval, security)
   - At least one human (Henrik) or trusted agent review
6. **When reusing skills:**
   - Import via clear reference (path or registry)
   - Log usage for monitoring
7. **When a skill needs improvement:**
   - Create new version (semantic versioning)
   - Never edit in place without PR + review

## Recommended Workflow for New Skills

1. Use `gap-analysis-facilitator` to identify need
2. Use `skill-creator` or `prompt-architecting` to draft
3. Copy `templates/SKILL.md.template` and fill in
4. Add `eval.yaml` (and `redteam.yaml` if applicable) and any `examples/`
5. Open PR → CI runs lifecycle gates
6. Get approval → merge → tag version
7. Integrate into target agent (e.g. Orchestrator)
8. Monitor and iterate

## Available Tools & Skills in This Repo (meta)
- `skill-creator` — helps create new skills
- `gap-analysis-facilitator` — identifies missing capabilities
- `prompt-architecting` — designs high-quality prompts
- `coding-cli-session-facilitator` — helps with implementation

## Contact / Escalation
- Owner: Henrik
- Primary AI-assistant: Grok
- For urgent changes: open issue with label `lifecycle` or `security`

**Last updated:** 2026-05-28
**Status:** Active — all agents must comply
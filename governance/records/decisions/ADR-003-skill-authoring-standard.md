# ADR-003: Skill Authoring Standard

**Status:** Accepted
**Date:** 2026-05-28
**Deciders:** Henrik (owner)
**Supersedes:** none
**Related:** [ADR-001](ADR-001-skill-metadata-schema.md), [ADR-005](ADR-005-skill-lifecycle-standard.md)

## Context

Skills authored ad-hoc — without a shared structural standard — produce inconsistent trigger descriptions, missing safety sections, and incompatible metadata. The repository requires a normative standard that every author (human or AI agent) follows when creating or revising a SKILL.md.

ADR-001 defines the metadata schema. This ADR defines the *authoring process* and *structural rules* that produce a skill conforming to that schema.

## Decision

Every skill authored in this repository follows the five-stage process below. No file is committed to `skills/` until all five stages have been completed or explicitly waived with a documented reason.

### Stage 1: Justify

Before writing a single line of SKILL.md, the author must confirm:

- The gap-analysis-facilitator skill has been run against the proposed capability.
- `skills/INDEX.md` contains no existing skill with a substantially overlapping `description`.
- A concrete agent failure mode (transcript evidence, frequency, cost) has been captured in `skills/<category>/<skill-name>/discover/gap-analysis-YYYY-MM-DD.md`.
- Owner approval (Henrik) has been obtained to proceed.

**Anti-pattern to reject:** authoring a skill "because it would be useful" without failure evidence.

### Stage 2: Structure

1. Copy `templates/SKILL.md.template` verbatim to `skills/<category>/<skill-name>/SKILL.md`. Do not invent a structure.
2. Set `metadata.status: experimental` and `metadata.lifecycle_phase: create`. Never set these to `active` at authoring time.
3. Write the `description` field in third-person imperative, 1–1024 characters, including both positive triggers ("Use when…") and negative triggers ("Don't use for…"). No first- or second-person pronouns.
4. Name the parent directory after the `name` field value exactly (kebab-case, 1–64 characters).
5. Limit `SKILL.md` to 500 lines. Move large schemas, examples, and rule sets to `references/` or `assets/`.

### Stage 3: Body

1. Write every step as a deterministic instruction with an explicit gate or exit condition. No vague guidance ("consider", "think about").
2. Include an **Anti-Patterns to Reject** section listing at least two failure modes the skill must detect and refuse.
3. Include an **Error Handling** section listing at least two common failure states and their recovery instructions.
4. Place all source citations in `references/sources.md`, not inline.
5. Place all output scaffolds and deliverable templates in `assets/`.
6. Do not add `README.md`, `CHANGELOG.md`, or `INSTALLATION.md` inside the skill directory.
7. Allowed subdirectories (one level deep only): `scripts/`, `references/`, `assets/`.

### Stage 4: Evaluate

1. Author `eval.yaml` at the skill root following the skillgrade format (see [ADR-002](ADR-002-evals-architecture.md)).
2. Tasks must be drawn from real failure modes captured in Stage 1, not hypothetical cases.
3. Minimum 20 tasks at first commit. Each task must include a reference solution.
4. For skills that consume external or untrusted input, also author `redteam.yaml` at the skill root.
5. Set `metadata.eval_score: "0.00"` and `metadata.last_tested: YYYY-MM-DD` (today's date) until the eval suite has actually been run.

### Stage 5: Validate

Run these commands and confirm all pass before opening a PR:

```bash
python3 tools/validate-skill-metadata.py --file skills/<category>/<skill-name>/SKILL.md
npx --yes markdownlint-cli2 "**/*.md" "#node_modules"
```

Set `metadata.security_status` to the actual security review outcome, not `passed` prematurely.

## Consequences

**Positive:**

- Every skill in the repository shares the same structure, making discovery, review, and maintenance uniform.
- The five-stage process gates quality at authoring time rather than at review time.
- Mandatory failure-mode justification prevents skill sprawl.

**Negative:**

- The process adds friction for trivial skills. Stage 1 can feel bureaucratic for a one-page helper skill.
- Authors unfamiliar with skillgrade must learn the `eval.yaml` format before passing Stage 4.

**Neutral:**

- This ADR supersedes no prior decision; it formalises the process described informally in `setup/04-SKILL-LIFECYCLE.md` phases 2–3 (now superseded by [ADR-005](ADR-005-skill-lifecycle-standard.md)).

## Source log

- `templates/SKILL.md.template` (canonical schema)
- [ADR-001](ADR-001-skill-metadata-schema.md) (metadata schema)
- [ADR-002](ADR-002-evals-architecture.md) (evals architecture)
- mgechev/skills-best-practices checklist, sha 979bd03
- Anthropic, "Equipping agents for the real world with Agent Skills," 2025-10-16

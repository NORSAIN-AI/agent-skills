# ADR-004: Skill Review Standard

**Status:** Accepted
**Date:** 2026-05-28
**Deciders:** Henrik (owner)
**Supersedes:** none
**Related:** [ADR-001](ADR-001-skill-metadata-schema.md), [ADR-003](ADR-003-skill-authoring-standard.md), [ADR-005](ADR-005-skill-lifecycle-standard.md)

## Context

Without a defined review standard, PRs that introduce or modify skills are merged on subjective "looks good" judgement. This creates two risks: (a) low-quality skills that pass automated gates but fail in practice, and (b) high-risk skills that bypass safety review because there is no mandatory checklist.

The review standard must be executable by both human reviewers and trusted AI agents, must integrate with the existing CI gate structure, and must produce a traceable outcome record.

## Decision

Every PR that adds or modifies a skill under `skills/` must pass a two-layer review before merge: an automated gate layer and a manual review layer. Both layers must produce a green outcome.

### Layer 1: Automated Gates (CI)

The following must all exit 0 in GitHub Actions before any manual review begins:

| Gate | Tool | Threshold |
|------|------|-----------|
| Markdown lint | `markdownlint-cli2` | exit 0 |
| Secret scan | `gitleaks` | zero findings |
| Metadata schema | `tools/validate-skill-metadata.py` | prints SUCCESS |
| Skill eval smoke | `skillgrade --smoke` | ≥ 0.8 pass rate |
| Security red-team | `promptfoo redteam` (where `redteam.yaml` exists) | zero critical findings |

Smoke eval and red-team gates are active once the first skill reaches `lifecycle_phase: test`. Until then, they are advisory-only (CI warns but does not block). This is a temporary exception; both gates become blocking when `lifecycle_phase: govern` is first reached by any skill.

### Layer 2: Manual Review Checklist

The reviewer (human or trusted agent) must verify each item and record the outcome as a PR comment or review body before approving:

#### Justification

- [ ] A gap-analysis deliverable exists in `discover/` and confirms no existing skill overlaps.
- [ ] At least one concrete agent failure mode is cited.

#### Structure

- [ ] `name` matches parent directory name (kebab-case).
- [ ] `description` contains both positive and negative triggers in third-person imperative.
- [ ] No `README.md`, `CHANGELOG.md`, `INSTALLATION.md` in skill directory.
- [ ] Only `scripts/`, `references/`, `assets/` as subdirectories (flat, one level).
- [ ] `SKILL.md` is under 500 lines.

#### Body quality

- [ ] Every step has a deterministic instruction and an explicit gate or exit condition.
- [ ] Anti-patterns section lists at least two failure modes with corrective actions.
- [ ] Error handling section lists at least two failure states with recovery instructions.
- [ ] No first- or second-person pronouns in the SKILL.md body.

#### Safety

- [ ] `metadata.security_status` reflects the actual security review state (not prematurely set to `passed`).
- [ ] Skills that consume external input have a `redteam.yaml`.
- [ ] No instructions that bypass permissions, expose secrets, execute destructive changes without approval, or approve their own high-risk changes.

#### Evals

- [ ] `eval.yaml` exists at the skill root with at least 20 tasks drawn from real failures.
- [ ] Each task has a reference solution.
- [ ] `metadata.eval_score` and `metadata.last_tested` reflect actual eval run results (not aspirations).

**Anti-patterns to reject at review:**
1. **Fabricated eval scores** — `eval_score` set to `"0.80"` or higher without a passing CI eval run. Corrective action: reset to `"0.00"` and require a passing run.
2. **Wrapper-only body** — skill body consists only of "call tool X" with no procedural knowledge. Corrective action: require the author to add decision criteria, failure handling, and anti-patterns.
3. **Overlapping descriptions** — description substantially overlaps an existing skill in `skills/INDEX.md`. Corrective action: require the author to either extend the existing skill or document why a new one is justified.
4. **Missing safety section** — skill consumes external input but has no `redteam.yaml` and no safety section. Corrective action: block merge until both are added.

### Review Outcome

The reviewer records one of four outcomes as a PR review or comment:

- **APPROVE** — all checklist items pass, CI is green, skill is ready to merge.
- **APPROVE WITH CHANGES** — minor issues noted; author must address before merge without re-review.
- **REWORK REQUIRED** — one or more checklist items fail; author must revise and re-request review.
- **REJECT** — fundamental gap, safety issue, or overlapping skill; skill should not be merged in its current form.

The outcome must use this exact phrasing so it is grep-able in the git history.

## Consequences

**Positive:**

- Every merged skill has passed a consistent, traceable quality and safety bar.
- The checklist is executable by AI agents, reducing review bottleneck on the sole human reviewer.
- Explicit APPROVE / REWORK / REJECT outcomes are auditable via `git log` and PR history.

**Negative:**

- The checklist adds ~10 minutes to each review. For trivial doc-only changes, this may feel excessive.
- AI agent reviewers may produce false positives on subjective checklist items (e.g., "procedural knowledge").

**Neutral:**

- The standard does not prescribe who reviews — any trusted agent or Henrik may serve as reviewer. Trust level is a separate governance question.

## Source log

- [ADR-001](ADR-001-skill-metadata-schema.md)
- [ADR-002](ADR-002-evals-architecture.md)
- [ADR-003](ADR-003-skill-authoring-standard.md)
- mgechev/skills-best-practices checklist, sha 979bd03
- OWASP Top 10 for Agentic Applications, December 2025
- SkillAttack paper, arxiv:2604.04989, April 2026

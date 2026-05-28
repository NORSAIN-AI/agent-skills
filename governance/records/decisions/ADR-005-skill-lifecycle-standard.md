# ADR-005: Skill Lifecycle Standard

**Status:** Accepted
**Date:** 2026-05-28
**Deciders:** Henrik (owner)
**Supersedes:** `setup/04-SKILL-LIFECYCLE.md` (v1.1, 2026-05-26) — that document is now deprecated and kept for historical reference only.
**Related:** [ADR-001](ADR-001-skill-metadata-schema.md), [ADR-002](ADR-002-evals-architecture.md), [ADR-003](ADR-003-skill-authoring-standard.md), [ADR-004](ADR-004-skill-review-standard.md)

## Context

`setup/04-SKILL-LIFECYCLE.md` defined the eight-phase lifecycle as a living process document. With the establishment of `governance/records/decisions/` as the canonical home for normative decisions, the lifecycle standard must be re-homed here as a traceable ADR so that: (a) it is co-located with the other standards it references, (b) changes to the lifecycle are recorded as ADR revisions with a rationale, and (c) AI agents find all normative rules in one directory.

The lifecycle itself does not change — this ADR is a re-homing, not a redesign.

## Decision

Every skill in this repository follows the eight-phase lifecycle defined below. Phase transitions are gated; a skill may not advance without completing its gate. All phase state is recorded in `metadata.lifecycle_phase` in the skill's `SKILL.md`.

### Phase 1: Discover

- **Trigger:** A perceived capability gap or a proposal to build skill X.
- **Activities:** Run `gap-analysis-facilitator`. Capture concrete agent failure evidence. Audit `skills/INDEX.md` and known external registries before declaring a gap.
- **Artifacts:** `skills/<category>/<proposed-name>/discover/gap-analysis-YYYY-MM-DD.md` with a recommendation (author / extend / document / reject).
- **Gate:** Recommendation is "Author new skill" with a documented validation criterion. Owner approval required to advance.

### Phase 2: Create

- **Activities:** Follow [ADR-003](ADR-003-skill-authoring-standard.md) in full. Copy `templates/SKILL.md.template`. Fill every required field. Move citations to `references/sources.md`, output scaffolds to `assets/`.
- **Artifacts:** `SKILL.md`, `eval.yaml`, optional `scripts/`, `references/`, `assets/`.
- **Gate:** Skill validates against ADR-001 schema (`tools/validate-skill-metadata.py` prints SUCCESS). Status is `experimental`, `lifecycle_phase` is `create`.

### Phase 3: Test

- **Activities:** Author `eval.yaml` in skillgrade format. Minimum 20 tasks from real failures, each with a reference solution. For skills consuming external input, author `redteam.yaml`. Track `n_turns`, `n_total_tokens`, `time_to_last_token`.
- **Artifacts:** `eval.yaml`, optionally `redteam.yaml`, deterministic graders under `scripts/`.
- **Gate:** `skillgrade --regression --ci --threshold=0.8` passes. Promptfoo red-team has zero critical findings. Full architecture in [ADR-002](ADR-002-evals-architecture.md).

### Phase 4: Govern

- **Activities:** Automated CI gates run (see [ADR-004](ADR-004-skill-review-standard.md) Layer 1). Manual review checklist completed (ADR-004 Layer 2). Decision Record authored if any choice affects future skills.
- **Artifacts:** Updated ADR if applicable, PR review trail, CI artifact bundle.
- **Gate:** All automated checks green AND at least one human or trusted agent produces an APPROVE outcome per ADR-004.

### Phase 5: Version & Package

- **Activities:** Bump `metadata.version` per semver (MAJOR for breaking changes; MINOR for new capability; PATCH for fix or doc-only). Update `metadata.last_tested`. Git tag: `skills/<category>/<skill-name>/vX.Y.Z`. Register or update the skill in `skills/INDEX.md`.
- **Artifacts:** Git tag, `skills/INDEX.md` row, updated `metadata.version`.
- **Gate:** Tag created with passing CI build.

### Phase 6: Reuse & Integrate

- **Activities:** Reference the skill by path in the consuming agent's configuration. Add observability: log skill invocations, durations, token counts, outcomes.
- **Artifacts:** Integration entry in the consuming agent's manifest; usage log entries.
- **Gate:** At least one production agent successfully triggers the skill on real workflow input. Set `metadata.status: active`, `metadata.lifecycle_phase: reuse`.

### Phase 7: Monitor & Iterate

- **Activities:** Periodic regression runs (weekly via scheduled GitHub Action). Track eval drift across model upgrades. Triage feedback. Open issues for regressions.
- **Artifacts:** Scheduled CI run results as GitHub Actions artifacts. Issues labelled `lifecycle:monitor`.
- **Gate:** Continuous. A regression-suite drop of more than 10 percentage points from baseline triggers a return to Phase 3.

### Phase 8: Retire

- **Activities:** Set `metadata.status: deprecated` and `metadata.lifecycle_phase: retire`. Write a migration guide pointing to the replacement or runbook. Wait one full lifecycle interval (default: 30 days) before archival. Capture lessons learned in a closing ADR.
- **Artifacts:** Deprecation notice, migration guide, closing ADR.
- **Gate:** Owner approval AND no active consumers (verified by grepping consuming agent configs).

### Lifecycle metadata

The `metadata.lifecycle_phase` field in `SKILL.md` is authoritative. Allowed values: `discover | create | test | govern | version | reuse | monitor | retire`. See [ADR-001](ADR-001-skill-metadata-schema.md) for the full schema.

### Governance rules

- All phase transitions require their named gate.
- Every significant decision is recorded as an ADR under `governance/records/decisions/`.
- Quarterly lifecycle audit by owner: count skills per phase, identify stalled skills, retire dead ones.

## Consequences

**Positive:**

- The lifecycle is now a versioned, traceable ADR rather than an editable process document, making changes auditable.
- Co-location with ADR-001 through ADR-004 gives AI agents a single directory to read for all normative standards.

**Negative:**

- `setup/04-SKILL-LIFECYCLE.md` becomes a deprecated file that must be maintained with a redirect for backward compatibility.
- ADR revision is heavier than editing a process document; minor lifecycle tweaks now require an ADR update.

**Neutral:**

- The eight phases and their gates are unchanged from v1.1 of `setup/04-SKILL-LIFECYCLE.md`.

## Source log

- `setup/04-SKILL-LIFECYCLE.md` v1.1, 2026-05-26 (superseded by this ADR)
- Agent Skills Open Standard, agentskills.io/specification, accessed 2026-05-26
- Anthropic Engineering, "Equipping agents for the real world with Agent Skills," 2025-10-16
- Anthropic Engineering, "Demystifying Evals for AI Agents," 2026-01-09
- SkillAttack paper, arxiv:2604.04989, April 2026
- OWASP Top 10 for Agentic Applications, December 2025

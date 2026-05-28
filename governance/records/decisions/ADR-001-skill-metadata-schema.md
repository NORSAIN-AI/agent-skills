# ADR-001: SKILL.md metadata schema

**Status:** Accepted
**Date:** 2026-05-26
**Deciders:** Henrik (owner), Claude (research)
**Supersedes:** none

## Context

The agent-skills repository requires a metadata standard for every skill that satisfies two competing constraints:

1. **Interoperability** — skills should be loadable by any runtime that follows the Agent Skills Open Standard (agentskills.io, December 2025), including Claude Code, Cursor, and Anthropic's official tooling
2. **Governance** — NORSAIN-AI's Ultra Lean AI Playbook requires lifecycle state (`lifecycle_phase`, `last_tested`, `eval_score`, `security_status`) embedded in the skill itself so a single `git grep` answers "is this skill production-ready?"

These constraints conflict at the surface level: the Open Standard frontmatter is deliberately minimal (`name`, `description`, optional `license`, `compatibility`, `metadata`, `allowed-tools`). It does not define fields for lifecycle state.

Research (see Source Log) confirmed:

- Anthropic's spec at agentskills.io/specification limits required top-level fields to `name` and `description`. The `metadata:` block is explicitly designed as a key-value extension surface where "clients use this to store properties not defined by the spec."
- No surveyed ecosystem (OpenAI plugin manifest, LangChain Hub, CrewAI, MCP server.json, HuggingFace model card) ships lifecycle state in its manifest. HuggingFace's `model-index` block comes closest with eval results.
- Therefore NORSAIN's lifecycle fields are differentiating rather than non-standard — they have no industry parallel to align with.

## Decision

Every SKILL.md in this repository uses the following structure:

1. **Top-level fields** match the Agent Skills Open Standard exactly. No NORSAIN extensions at the top level.
2. **NORSAIN lifecycle and governance fields** live inside the `metadata:` block, as the spec permits.
3. **Required NORSAIN metadata fields**: `version`, `status`, `lifecycle_phase`, `category`, `last_tested`, `eval_score`, `security_status`, `owners`, `cost_profile`.
4. **Optional NORSAIN metadata fields**: `dependencies`, `primary_sources`.

The canonical schema lives in `templates/SKILL.md.template`. CI validates every SKILL.md against this schema.

## Consequences

**Positive:**

- Skills authored in this repo can be installed by any Open Standard runtime; unknown `metadata` fields are ignored per spec
- A single `git grep "lifecycle_phase: active"` answers "what is production-ready?"
- Adding a NORSAIN-specific field never breaks third-party runtimes
- No need to vendor or fork the Open Standard

**Negative:**

- Lifecycle data is structurally nested one level deeper than convenient (`metadata.lifecycle_phase` vs. `lifecycle_phase`)
- CI must validate the inner schema separately from the outer Open Standard schema
- Cross-repo skills that originated outside NORSAIN will not carry our lifecycle fields and must be backfilled

**Neutral:**

- The `security_status: pending-initial-review` default means freshly authored skills are explicitly marked as unverified, which is the truthful state but visible to consumers

## Validation

A SKILL.md passes the NORSAIN governance gate when:

- `name` matches the parent directory name and follows kebab-case
- `description` is between 1 and 1024 characters
- `description` contains no first- or second-person pronouns (third-person imperative only — per the checklist in `mgechev/skills-best-practices/skill/references/checklist.md`)
- All required `metadata` fields are present and non-empty
- `version` is a valid semver
- `lifecycle_phase` is one of the eight defined phases
- `last_tested` is an ISO-8601 date
- `eval_score` is a numeric string between "0.00" and "1.00"
- `security_status` is `passed`, `failed`, or `pending-<reason>` / `exempt-<reason>`

The skill directory structure also passes when:

- Only `scripts/`, `references/`, `assets/` exist as subdirectories (mgechev rule; vendor sha 979bd03)
- No `README.md`, `CHANGELOG.md`, or `INSTALLATION.md` inside the skill directory
- `SKILL.md` is under 500 lines
- `eval.yaml` lives at the skill root, not under `evals/`

**Implementation:** `tools/validate-skill-metadata.py` runs in CI on every PR. It is adapted from `mgechev/skills-best-practices/skill/scripts/validate-metadata.py` (sha 979bd03, no upstream license) with inline attribution and NORSAIN-specific extensions for full metadata-block validation.

## Source log

- Agent Skills Open Standard specification, agentskills.io/specification, accessed 2026-05-26
- Anthropic, "Equipping agents for the real world with Agent Skills," 2025-10-16, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Claude Code plugins reference, code.claude.com/docs/en/plugins-reference, accessed 2026-05-26
- MCP specification 2025-06-18, modelcontextprotocol.io/specification/2025-06-18, accessed 2026-05-26
- HuggingFace model card docs, huggingface.co/docs/hub/en/model-cards, accessed 2026-05-26

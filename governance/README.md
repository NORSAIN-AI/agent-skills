---
diataxis: reference
doc-type: component-overview
---

# Governance Component

**Component:** governance/
**HLD reference:** [HLD-AGENT-SKILLS-002](../docs/reference/HLD-agent-skills-repository.md), section 5
**Status:** Active

This directory is the repository-level governance control plane. It defines the standards, registers, and decision records that all skills and contributors must follow. It does **not** contain executable agent skills.

## Structure

```
governance/
├── standards/          # Normative skill-authoring, review, and lifecycle standards
├── registers/          # Skill register pointer and decision register index
└── records/
    └── decisions/      # Architecture Decision Records (ADRs)
```

## Trust Level

High trust. Changes to this directory require explicit owner approval (Henrik) and, where applicable, an ADR recording the decision.

## Subdirectory purposes

### standards/

Contains normative standards governing how skills are authored, reviewed, and progressed through their lifecycle. Each standard is an ADR cross-reference or a standalone normative document.

Current standards are authored as ADRs under `records/decisions/`. This directory will hold derived summary files once the ADR count warrants it.

### registers/

Contains two registers:

- `skill-register.md` — pointer to the live skill registry at `skills/INDEX.md`
- `decision-register.md` — index table of all ADRs under `records/decisions/`

### records/decisions/

All Architecture Decision Records (ADRs) for this repository. ADRs record significant choices that affect future skills, the lifecycle process, or the governance model. See [ADR-003](records/decisions/ADR-003-skill-authoring-standard.md) for the skill-authoring standard, [ADR-004](records/decisions/ADR-004-skill-review-standard.md) for the review standard, and [ADR-005](records/decisions/ADR-005-skill-lifecycle-standard.md) for the lifecycle standard.

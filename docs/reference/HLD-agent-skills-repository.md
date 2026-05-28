# High-Level Design (HLD): NORSAIN Agent Skills Repository

**Document ID**: HLD-AGENT-SKILLS-002  
**Version**: 1.0  
**Date**: 2026-05-28  
**Status**: Draft – Ready for Architecture Review Board (ARB)  
**Author**: Grok (NORSAIN HLD Generator)  
**Project**: ~/projects/development/agent-skills/  
**Classification**: Internal – Development Asset  

---

## Executive Summary

The NORSAIN Agent Skills Repository establishes a single, centralized, domain-organized source of truth for all reusable agent skills used across multiple AI coding and governance runtimes (Claude Code, Grok Build, Cursor, Custom GPTs, and future platforms). 

It implements a governed skill portfolio model with strict separation between repository governance and executable skills, Review Gates as first-class citizens, progressive disclosure, and a clear skill lifecycle. The design prioritizes local-first operation, human oversight, runtime neutrality, and long-term maintainability in line with the Ultra Lean AI Playbook.

This HLD defines the high-level architecture, principles, major components, and governance model. Detailed skill structures, standards, and implementation waves are deferred to supporting specifications and ADRs.

---

## 1. Purpose and Scope

**Purpose**: Provide a controlled, versioned, and governed portfolio of reusable skills that enable consistent, high-quality, and auditable behavior across all NORSAIN AI agents, while remaining independent of any single vendor runtime.

**Primary Goals**:
- Establish one authoritative repository for skill definition, governance, evaluation, and packaging.
- Enforce domain-driven organization (governance, engineering, writing, and future domains) rather than vendor or tool alignment.
- Embed Review Gates, skill lifecycle management, and safety controls as mandatory architectural elements.
- Support progressive adoption across multiple agent platforms without structural changes.

**Scope**:
- Repository-level governance, standards, registers, and records.
- Source-of-truth skill definitions organized by domain.
- Skill lifecycle states and evaluation framework.
- High-level packaging model for runtime-specific distributions.
- Integration with existing NORSAIN governance artifacts (constitutions, policies, standards, decision records).

**Out of Scope** (addressed in LLD or separate ADRs):
- Concrete SKILL.md content or prompt engineering details.
- Specific plugin implementation code or runtime adapters.
- Migration scripts for existing flat skills in `~/.claude/skills/`.
- Runtime execution semantics or memory state.

---

## 2. System Context

The Agent Skills Repository operates as a core internal development asset within Henrik’s project portfolio and the broader NORSAIN AI ecosystem.

**External Systems and Actors**:
- **Human Operator (Henrik)**: Ultimate approver via Review Gates; owner of repository governance.
- **AI Agent Runtimes**: Claude Code, Grok Build, Cursor, Gemini CLI, Custom GPTs, and future platforms – consume skills via wrappers or plugin packs.
- **NORSAIN Governance Layer**: `~/projects/governance/` provides normative policies, constitutions, and decision records that the repository must align with.
- **Custom Agent Team**: Orchestrator, DevSecOps Specialist, AI Security Specialist, Platform Architect, Docs as Code Architect – primary consumers of governed skills.
- **Skill Installer / CLI Tools**: Future integration point for syncing approved skills to local `~/.claude/skills/`.

**Context Diagram (C4 Level 1)**:

```mermaid
C4Context
    title System Context - NORSAIN Agent Skills Repository

    Person(henrik, "Henrik\n(Owner & ARB)", "Primary approver and maintainer")
    System_Boundary(agentSkills, "Agent Skills Repository") {
        System(agentSkillsRepo, "Agent Skills Repository", "Centralized, domain-organized skill portfolio")
    }
    System_Ext(governance, "NORSAIN Governance\n(~/projects/governance/)", "Normative policies, constitutions, ADRs")
    System_Ext(runtimes, "Agent Runtimes\n(Claude Code, Grok Build, Cursor...)", "Multiple runtime consumers")
    System_Ext(customAgents, "Custom Agent Team", "Orchestrator, Specialists, Architects")

    Rel(henrik, agentSkillsRepo, "Defines, reviews, approves via Review Gates")
    Rel(agentSkillsRepo, governance, "Aligns with and references")
    Rel(runtimes, agentSkillsRepo, "Consume packaged skills (read-only)")
    Rel(customAgents, agentSkillsRepo, "Invoke governed skills")
    Rel(henrik, governance, "Maintains normative layer")
```

---

## 3. Stakeholders and Concerns

| Stakeholder              | Primary Concerns                                      | Influence Level |
|--------------------------|-------------------------------------------------------|-----------------|
| Henrik (Owner/Architect) | Governance integrity, long-term maintainability, alignment with Ultra Lean principles, no vendor lock-in | High |
| Custom Agent Team        | Discoverability, consistency, reliability, clear trigger conditions, Review Gate behavior | High |
| Multiple Runtime Vendors | Runtime neutrality, portable skill contracts, minimal adaptation effort | Medium |
| Future Contributors      | Clear contribution model, low onboarding friction, explicit standards | Low (initial) |
| Architecture Review Board| Compliance with NORSAIN HLD standard, risk mitigation, decision traceability | High |

**Key Concerns Addressed**:
- Prevention of skill sprawl through lifecycle states and central register.
- Elimination of vendor lock-in via runtime-agnostic source skills.
- Human oversight enforced through mandatory Review Gates for governance-sensitive skills.

---

## 4. Architecture Overview

**Core Architectural Style**: Domain-driven repository with strict separation of concerns and human-in-the-loop governance.

**Guiding Principles** (enforced at HLD level):
- **One Repository, Many Skill Domains**: All skills reside in a single repository. Domains separate purpose (governance, engineering, writing, research, operations, security, data, product) rather than creating premature separate repositories.
- **Skills Before Plugins**: Authoritative skills exist only in `skills/<domain>/<skill-name>/`. Plugins and runtime packs are derived, read-only distribution artifacts.
- **Review Gates Are First-Class**: Governance-sensitive skills must produce explicit Review Gate outcomes (`APPROVE`, `APPROVE WITH CHANGES`, `REWORK REQUIRED`, `REJECT`).
- **Progressive Disclosure**: Minimal SKILL.md frontmatter with optional subdirectories for references, templates, examples, and evaluations loaded only when required.
- **Records Over Evidence**: Use of `records/`, `registers/`, and `decisions/` terminology for governance artifacts.
- **Runtime Neutrality**: No structural dependency on any single agent platform.

**High-Level Separation**:
- **Control Plane**: Repository governance, standards, registers, Review Gates, and human approval (high trust).
- **Execution Plane**: Agent runtimes loading and invoking skills (lower trust, read-only access to approved skills).

---

## 5. Major Components

The repository comprises six major logical components:

1. **Governance Component** (`governance/`): Defines repository-level standards, skill authoring/review/lifecycle rules, registers, and decision records. Does **not** contain executable agent skills.
2. **Skills Component** (`skills/`): Source of truth for all reusable skills, organized by domain (governance/, engineering/, writing/, and future domains). Each skill follows a standardized contract with progressive disclosure.
3. **Templates Component** (`templates/`): Controlled, reusable starting points for new skills, HLD/LLD documents, decision records, and Review Gate outputs.
4. **Evaluations Component** (`evaluations/`): Structured test suites for trigger correctness, output quality, safety, and regression behavior.
5. **Plugins Component** (`plugins/`): Runtime-specific packaging structures (initially `claude-code/`). These are generated artifacts only.
6. **References Component** (`references/`): Supporting internal and external material that should not be duplicated inside individual skills.

All components operate under local-first constraints with no external secrets or runtime state stored in the repository.

**Container Diagram (C4 Level 2)**:

```mermaid
C4Container
    title Container Diagram - Agent Skills Repository

    Container_Boundary(repo, "Agent Skills Repository") {
        Container(gov, "Governance", "Markdown + Git", "Standards, registers, lifecycle rules, decision records")
        Container(skills, "Skills", "Markdown + Git", "Source-of-truth skill definitions by domain")
        Container(templates, "Templates", "Markdown", "Reusable skill and document templates")
        Container(evals, "Evaluations", "Markdown + Test Cases", "Trigger, output, safety, regression tests")
        Container(plugins, "Plugins", "Generated Packs", "Runtime-specific distributions (derived)")
        Container(refs, "References", "Markdown", "Supporting internal/external material")
    }

    Person(henrik, "Henrik")
    System_Ext(runtimes, "Agent Runtimes")

    Rel(henrik, gov, "Maintains standards & approves via Review Gates")
    Rel(henrik, skills, "Authors & reviews")
    Rel(skills, evals, "Validated by")
    Rel(skills, plugins, "Packaged into (one-way)")
    Rel(plugins, runtimes, "Distributed to")
    Rel(runtimes, skills, "Invoke approved skills (read-only)")
```

---

## 6. Data Flow

**Primary Skill Lifecycle Flow** (high-level):

```
Idea / Register Entry
  → Skill folder created from template (Draft state)
  → Authoring + references/templates/examples added
  → Evaluation cases defined
  → Human Review Gate executed
  → State transition: Draft → Reviewed → Active (or Rework/Reject)
  → Active skills eligible for packaging into plugin distributions
  → Plugin packs generated and registered (derived artifacts only)
  → Agents consume via runtime detection of trigger terms
  → Review Gate outcome produced when skill is governance-sensitive
```

All state transitions and approvals are recorded in `governance/records/decisions/` and the central skill register. No runtime memory or generated artifacts are persisted in the repository.

---

## 7. Integration Points

- **NORSAIN Governance Layer**: Direct alignment with `~/projects/governance/` normative documents (constitutions, policies, standards, runbooks, decision records).
- **Existing Custom Skills**: Mapping of current skills from `~/.claude/skills/` into the new domain structure (separate migration ADR).
- **Agent Runtimes**: Read-only consumption via future skill-installer and plugin wrappers.
- **Review Gate Infrastructure**: Integration with existing review-gate-operator patterns used by the custom agent team.
- **Documentation Standards**: Alignment with writing-arc42-documentation and writing-standards skills.

---

## 8. Security and Trust Boundaries

**Zero-Trust Model**:
- Repository contains **no secrets, tokens, credentials, .env files, database dumps, or private customer data**.
- All skills execute in sandboxed agent environments.
- Skills that are governance-sensitive or high-risk must include an explicit safety section and undergo mandatory Review Gate.
- Skills must never instruct agents to bypass permissions, expose secrets, execute destructive changes without approval, write outside the requested repository scope, or approve their own high-risk changes.

**Trust Boundaries**:
- **High Trust**: Human operator + Review Gates + repository governance (`governance/`).
- **Lower Trust**: Agent runtimes and plugin packs (read-only access to approved skills only).

Domain isolation limits blast radius. A change in `skills/engineering/` cannot affect `skills/governance/` without explicit cross-domain review.

---

## 9. Deployment Topology

**Primary Topology (Current State)**:
- Local WSL2 filesystem under `~/projects/development/agent-skills/`.
- Git-managed with local-first operation.
- No cloud execution or external LLM dependency for repository operations.

**Future Options** (subject to separate ADR):
- Private Git repository (self-hosted or encrypted backup).
- Read-only mirror for distributed agent teams.
- Optional hybrid sync to `~/.claude/skills/` via controlled installer.

The repository itself remains fully local-first and air-gapped capable.

---

## 10. Observability and Operations

**Key SLIs / SLOs**:
- 100% of active skills listed in central skill register with defined lifecycle state.
- 100% of governance-sensitive skills produce explicit Review Gate records.
- Trigger description completeness ≥ 95% (measured via register review).
- No secrets or runtime state present in repository at any time.

**Observability Mechanisms**:
- Git history and decision records provide full audit trail.
- Skill register serves as single source of truth for portfolio status.
- Future: Simple CLI status commands and integration with existing observability stack (no new external dependencies).

**Operational Runbooks**: Maintenance, backup, and Review Gate procedures will be documented in `governance/` (self-referential use of the repository’s own skills).

---

## 11. Risks, Constraints, and Assumptions

**Major Risks and Mitigations**:
- **Skill Sprawl / Low-Quality Skills** → Mitigated by mandatory skill register, lifecycle states, and pre-addition register review.
- **Vendor Lock-In** → Mitigated by runtime-neutral source skills and explicit rejection of vendor-prefixed structures.
- **Plugin Drift** → Mitigated by treating all plugin packs as generated artifacts that must trace back to `skills/` source.
- **Unsafe or Overreaching Skills** → Mitigated by mandatory safety sections, safety tests, and Review Gates for high-risk skills.
- **Documentation Bloat** → Mitigated by progressive disclosure principle.

**Constraints**:
- Must remain fully functional in air-gapped WSL2 environment.
- Zero external LLM calls or paid services for core repository operations.
- Maximum cost efficiency and minimal maintenance overhead (Ultra Lean alignment).

**Assumptions**:
- Henrik remains primary maintainer and ARB approver in initial phase.
- Existing skills in `~/.claude/skills/` will be migrated according to a future ADR.
- Multiple agent runtimes will adopt the skill contract without requiring structural changes to the repository.

---

## 12. Alternatives Considered

1. **Flat Structure** (`~/.claude/skills/` current state): Rejected – poor discoverability, no domain isolation, weak governance.
2. **Vendor-Specific Repositories** (e.g., `claude-skills/`, `grok-skills/`): Rejected – creates lock-in and fragments the portfolio.
3. **Functional Organization** (e.g., `prompts/`, `tools/`, `workflows/`): Rejected – mixes concerns and reduces ownership clarity.
4. **Chosen Approach**: Domain-driven single repository with explicit governance/skills separation – best balance of control, scalability, runtime neutrality, and alignment with NORSAIN principles.

---

## 13. Decision Record References

This HLD supersedes the earlier draft HLD-AGENT-SKILLS-001. 

Key supporting decisions (to be formalized in separate ADRs):
- Decision 1: One Repository for All Agent Skills.
- Decision 2: Separate Repository Governance from Executable Skill Domains.
- Decision 3: Skills Are the Source of Truth; Plugins Are Derived.
- Decision 4: Minimal SKILL.md Frontmatter for Maximum Portability.

All future decisions will be recorded in `governance/records/decisions/` and cross-referenced here.

---

## 14. Review Status and Approval Record

**Current Status**: Draft – Structurally complete and ready for Architecture Review Board review.

**Next Steps** (post-ARB approval):
1. Approve this HLD.
2. Create ADR for detailed skill-authoring-standard, skill-review-standard, and skill-lifecycle-standard.
3. Execute Wave 1 implementation (repository skeleton + initial governance artifacts).
4. Execute Wave 2 (core skills: review-gate-operator, decision-record-writer, hld-designer, architecture-review-board, technical-writer, markdown-editor).
5. Define migration plan for existing skills in `~/.claude/skills/`.

**Approval**:
- [x] Henrik – Owner / Primary Maintainer Sign-off (2026-05-28, approved via session instruction "GO")
- [ ] Architecture Review Board – Formal Approval
- **Target Date**: TBD (recommended within 5 working days)

---

*This document strictly adheres to the NORSAIN AI HLD Standard v1.0 and the HLD vs LLD Distinction. It contains no implementation details, class diagrams, method signatures, or low-level artifacts. All concrete structures, standards, and implementation waves are defined in supporting specifications.*

**End of High-Level Design**

# Agent Skill Lifecycle

**Project:** agent-skills  
**Date:** 2026-05-26  
**Version:** 1.0 | **Status:** Draft  
**Owner:** Henrik / Grok (NORSAIN-AI)

## Purpose
This document defines the standardized, governed lifecycle for all skills in the `agent-skills` repository. Every skill must progress through these phases with appropriate gates, documentation, and automation to ensure quality, security, reusability, and alignment with the Ultra Lean AI Playbook and NORSAIN conventions.

## Lifecycle Phases

### 1. Discover
- **Activities:** Gap analysis (using gap-analysis-facilitator), search internal/external skill repositories, mine patterns from agent interactions, review community contributions, identify high-value opportunities.
- **Artifacts:** Gap analysis report, skill proposal (markdown issue or PR), stakeholder input.
- **Gate:** Proposal approved by owner (Henrik) or delegated agent.
- **Tools:** gap-analysis-facilitator, web_search, x_keyword_search, brainstorming-partner.

### 2. Create
- **Activities:** Design skill using SKILL.md template, prompt engineering (prompt-architecting skill), implement core logic (Markdown prompts + optional Python), add examples and documentation (Diátaxis style).
- **Artifacts:** `skills/<skill-name>/SKILL.md`, `README.md`, `examples/`, initial tests.
- **Gate:** Skill passes basic linting and template compliance.
- **Tools:** skill-creator, coding-agent-prompt-architect, prompt-architecting, writing-skills.

### 3. Test
- **Activities:** 
  - Unit tests for code components.
  - Evals (accuracy, relevance, security, cost, latency).
  - Adversarial testing (prompt injection, jailbreak resistance).
  - Integration tests with target agents (Orchestrator, DevSecOps Specialist, etc.).
  - Performance and token-usage benchmarks.
- **Artifacts:** `tests/`, eval reports, benchmark results, security scan report.
- **Gate:** All tests pass + manual review sign-off.
- **Tools:** pytest, custom eval harness, security scanning (CodeQL, etc.).

### 4. Govern
- **Activities:** Automated security/compliance checks (SAST, secret scanning, license check), peer review via PR, linkage to Decision Record (if significant change), NORSAIN convention validation, attribution and licensing.
- **Artifacts:** Updated Decision Record (if needed), PR review comments, compliance report.
- **Gate:** All automated checks green + at least one human (or trusted agent) approval.
- **Tools:** GitHub Actions, Dependabot, secret scanning, writing-decision-records.

### 5. Version & Package
- **Activities:** Semantic versioning (MAJOR.MINOR.PATCH), Git tagging, packaging for easy consumption (e.g., skill bundle or importable module), update skill registry/index.
- **Artifacts:** Git tag, `skills/<skill-name>/VERSION`, registry entry.
- **Gate:** Version bump approved.

### 6. Reuse & Integrate
- **Activities:** Import into custom agents, configure in agent workflows, add observability hooks (logging, tracing, metrics), monitor real-world usage and feedback.
- **Artifacts:** Integration examples, usage metrics, feedback log.
- **Gate:** Successful integration in at least one production agent.

### 7. Monitor & Iterate
- **Activities:** Collect usage data, detect drift (quality degradation, new requirements), gather feedback from agents and users, prioritize improvements.
- **Artifacts:** Monitoring dashboard (or simple metrics file), iteration backlog.
- **Gate:** Continuous — triggers new cycle (back to Create/Test).

### 8. Retire
- **Activities:** Mark as deprecated, provide migration guide, archive or remove after grace period, capture lessons learned in Decision Record.
- **Artifacts:** Deprecation notice, migration guide, final Decision Record.
- **Gate:** Owner approval + no active dependencies.

## Lifecycle Metadata (required in every SKILL.md)
```yaml
name: example-skill
version: 1.2.0
status: active | deprecated | experimental
lifecycle_phase: discover | create | test | govern | reuse | monitor | retire
last_tested: 2026-05-26
eval_score: 0.94
security_status: passed
owners: [henrik, grok]
dependencies: []
tags: [core, security, productivity]
```

## Automation & Tooling
- **CI/CD:** GitHub Actions workflow for lint, test, security scan, eval on every PR.
- **Skill Registry:** `skills/INDEX.md` or JSON registry for discoverability.
- **Templates:** `templates/SKILL.md.template`, `templates/eval-template.md`.
- **Agents:** Use Orchestrator to route lifecycle tasks; skill-creator for creation phase; dedicated test agent for evals.

## Governance
- All phase transitions require appropriate gates (automated + human/agent review).
- Every significant decision recorded in `docs/decisions/`.
- Quarterly lifecycle audit by owner.

**Next Action:** Implement this lifecycle as the first "meta-skill" in the repository (i.e., create a skill that helps manage other skills' lifecycle).
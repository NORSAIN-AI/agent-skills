> **Deprecated — historical reference only.** This document was written during the project initiation phase in May 2026. It is not an active instruction. See PROJECT.md for current scope and direction.

---

# Project Briefing Document

**Project Title:** agent-skills  
**Date:** 2026-05-26  
**Recommendation:** **Go** (with conditions)  
**Version:** 1.0 | **Status:** Draft for Review

## Executive Summary
Establish a governed, reusable repository under `~/projects/development/agent-skills` (GitHub: NORSAIN-AI/agent-skills) that manages the **complete lifecycle of agent skills** — discover, create, test, govern, reuse, and retire. This directly supports Henrik's Ultra Lean AI Playbook by providing modular, secure, documented, and evolvable skills that reduce duplication and accelerate custom agent development in a solo DevSecOps/AI security context.

## Problem & Opportunity
**Problem:** Scattered, unreviewed, and non-reusable agent skills/prompts lead to inefficiency, security gaps, and inability to scale multi-agent workflows (see 01-PROBLEM-FRAMING.md for full analysis).

**Opportunity:** Create a single source of truth that enforces the full **skill lifecycle** and DevSecOps practices from day one — discovery workflows, standardized creation (SKILL.md + templates), automated testing/evals, security scanning, governance gates, versioning, and reuse patterns. This positions NORSAIN-AI as a leader in ultra-lean, high-leverage, lifecycle-managed AI operations.

## Proposed Solution / Approach
- **Phase 1 (Week 1-2):** Initialize repository structure (skills/, docs/, examples/, tests/), add 3-5 core skills (e.g., skill-creator, brainstorming-partner, gap-analysis-facilitator), establish SKILL.md template and contribution guidelines.
- **Phase 2 (Week 3-4):** Integrate security (Dependabot, CodeQL, secret scanning), add CI/CD for linting/evals, populate 10+ skills, create decision records for key choices.
- **Phase 3 (Ongoing):** Continuous improvement via agentic workflows, quarterly reviews, public contributions where appropriate.
- Use existing scaffolding skills and project-initiation-workflow artifacts for governance.

## Value (Business & Technical)
- **Expected benefits:**
  - 50%+ reduction in prompt/skill duplication across agents.
  - Faster onboarding of new capabilities (hours instead of days).
  - Built-in compliance and security posture for all agent interactions.
  - Reusable across personal, work, and development projects.
- **Risk reduction:** Eliminates ad-hoc security reviews; provides audit trail via Git + Decision Records; enforces NORSAIN conventions.

## Effort Estimate
- **Person-weeks / Cost:** 1-2 person-weeks initial setup (primarily AI-assisted + Henrik review time); ongoing maintenance ~2-4 hours/week.
- **Timeline:** MVP ready in 2 weeks; production-grade (10 skills + full governance) in 4 weeks.
- **Resources:** WSL2 + GitHub (existing), no new infrastructure cost.

## Risks & Mitigations
- **Highest risks:**
  - Low initial adoption → Mitigation: Start with high-value skills for Orchestrator and DevSecOps Specialist; demonstrate immediate ROI.
  - Skill quality drift → Mitigation: Mandatory review gate + automated evals + SKILL.md standard.
  - Security exposure in public repo → Mitigation: Public for generic skills only; sensitive skills in private fork or encrypted; all skills pass security checklist before merge.
  - Scope creep → Mitigation: Strict "Out of Scope" in Problem Framing; use Decision Records for any expansion.

## RACI
| Role                        | Responsible | Accountable | Consulted          | Informed          |
|-----------------------------|-------------|-------------|--------------------|-------------------|
| Project Owner (Henrik)      | A           | A           | R                  | I                 |
| Primary AI-assistant (Grok) | R           | C           | A                  | I                 |
| Custom Agents (Orchestrator etc.) | C        | -           | R                  | I                 |
| Governance (NORSAIN)        | I           | -           | C                  | A                 |

## Recommendation & Next Steps
**Go** — The project has clear value, low risk, and strong alignment with existing infrastructure and Ultra Lean AI Playbook. 

**Conditions for start:**
1. Henrik approves this briefing (sign below).
2. Clone GitHub repo to `~/projects/development/agent-skills` (already created on GitHub).
3. Place all initiation artifacts in `docs/` with numbered prefixes (01-, 02-, etc.).
4. Define first 3 priority skills in a follow-up brainstorming session.
5. Activate branch protection, Dependabot, and secret scanning on GitHub repo immediately.

**Next immediate actions (this session):**
- Generate full scaffolding checklist and master checklist.
- Update GitHub README with project charter summary.
- Schedule first skill creation using skill-creator skill.

## References
- Problem Framing Document: `01-PROBLEM-FRAMING.md`
- Brainstorming notes: Internal team discussion (2026-05-26)
- Ultra Lean AI Playbook (Henrik)
- NORSAIN-AI/agent-skills GitHub repository
- project-initiation-workflow skill (this package)

**Approval:** ___________________________ Date: _____________ (Henrik)  

**AI-assistant sign-off:** Grok — 2026-05-26
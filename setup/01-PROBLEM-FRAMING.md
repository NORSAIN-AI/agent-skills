> **Deprecated — historical reference only.** This document was written during the project initiation phase in May 2026. It is not an active instruction. See PROJECT.md for current scope and direction.

---

# Problem Framing Document

**Project / ID:** agent-skills  
**Date:** 2026-05-26  
**Author:** Grok (Henrik's primary AI-assistant, NORSAIN-AI)  
**Version:** 1.0 | **Status:** Draft

## 1. Problem Statement (1–2 sentences)
There is currently no centralized, version-controlled, and governed repository that manages the **complete lifecycle of agent skills** — discovery, creation, testing, governance, versioning, reuse, and retirement. This results in duplicated effort, inconsistent quality, lack of security/compliance review, poor evals, and inability to scale the Ultra Lean AI Playbook across multiple custom agents (Orchestrator, DevSecOps Specialist, AI Security Specialist, Platform Architect, etc.) in a solo DevSecOps engineering context.

## 2. Background and Root Cause
- **Current situation:** Skills and prompts are defined ad-hoc in chat sessions, agent configurations, or scattered personal notes. No single source of truth exists under `~/projects/`.
- **Root cause analysis (5 Whys):**
  1. Why no central repo? → No formal project initiation for agent capabilities.
  2. Why ad-hoc? → Focus on immediate task execution rather than long-term reusability and governance.
  3. Why inconsistency? → Lack of standardized skill format, documentation, and review gates.
  4. Why security gaps? → No integrated DevSecOps practices (threat modeling, secret scanning, policy-as-code) for agent skills.
  5. Why scalability issue? → Skills not designed as modular, testable, and evolvable components aligned with NORSAIN conventions and agentic workflows.

## 3. Stakeholders
- **Direct users / affected parties:** Henrik (primary user and maintainer), custom multi-agent team (Orchestrator, DevSecOps Specialist, etc.), future internal/external consumers of skills.
- **Indirect stakeholders:** NORSAIN-AI governance, potential open-source contributors (public repo on GitHub).
- **Decision makers / owners:** Henrik (product owner), Grok as primary AI-assistant for initiation and maintenance.

## 4. Constraints & Non-Functional Requirements
- **Security / Compliance / Data Governance:** All skills must undergo security review; no hardcoded secrets; support for private knowledge bases; align with NORSAIN AI Security policies.
- **Scalability / Performance / Observability:** Skills must be lightweight, composable, and support evaluation (evals); observable via logging/ tracing in agent workflows.
- **Cost / TCO / Resources:** Ultra-lean approach — minimize token usage, prefer open models where possible, leverage existing WSL2 + GitHub infrastructure.
- **Technical / Platform (incl. WSL2):** Primary environment WSL2 on Windows; skills in Markdown (prompts/docs) + Python (code-based skills); Git-based versioning; integrate with Claude Code / Grok Build CLI agents.
- **Regulatory / Legal requirements:** MIT license for public components; clear attribution for reused knowledge; GDPR/privacy considerations for any personal data in skills.

## 5. Success Criteria (SMART and measurable)
- KPI 1 (Lifecycle Coverage): Repository supports the full skill lifecycle (discover → create → test → govern → reuse → retire) with documented processes and tooling within 14 days.
- KPI 2: At least 10 production-ready, documented skills within 30 days, each with SKILL.md, examples, tests, and eval results.
- KPI 3: 100% of skills pass automated security linting, manual review, and evals before merge to main.
- KPI 4: Skills are actively reused in at least 3 custom agents (e.g., Orchestrator, DevSecOps Specialist) with measurable reduction in prompt duplication (>50%).
- KPI 5: Full traceability — every skill change linked to a Decision Record or governance artifact; lifecycle status visible in repo metadata.

## 6. Key Assumptions
| Assumption | Status | Validation Plan |
|------------|--------|-----------------|
| Skills can be expressed primarily in Markdown + YAML with optional Python code | Validated | Pilot with 2-3 skills in first week |
| GitHub (NORSAIN-AI org) + WSL2 local clone is sufficient infrastructure | Validated | Repo already created; clone planned |
| Henrik will maintain as solo owner with AI-assistant support | Validated | Existing workflow with custom agents |
| Public repo is acceptable for non-sensitive skills (private fork for sensitive) | To validate | Decision in Project Briefing |

## 7. Out of Scope
- Building a full agent runtime or orchestration platform (focus on skills only).
- Migrating all existing ad-hoc skills immediately (phased approach).
- Commercial monetization or external marketplace in phase 1.
- Support for non-English skills (initially English + Norwegian as needed).

## 8. Skill Lifecycle Requirements
The repository shall implement and enforce the complete **Agent Skill Lifecycle**:

1. **Discover** — Gap analysis, search existing skills (internal + external), pattern mining from agent interactions, community contributions.
2. **Create** — Standardized SKILL.md template, prompt-architecting, skill-creator workflow, versioned Markdown + optional Python code.
3. **Test** — Unit tests, integration tests, evals (accuracy, security, cost, latency), adversarial testing, performance benchmarks.
4. **Govern** — Automated security scanning (SAST/secret scanning), manual review gate, Decision Record linkage, NORSAIN convention compliance, license/attribution checks.
5. **Version & Package** — Semantic versioning, Git-based releases, dependency management, packaging for easy reuse in agents.
6. **Reuse & Integrate** — Easy import into custom agents (Orchestrator, etc.), prompt injection protection, observability hooks.
7. **Monitor & Iterate** — Usage metrics, drift detection, feedback loops from agents, automated deprecation alerts.
8. **Retire** — Controlled deprecation, archival, migration paths, lessons learned capture.

All skills must carry lifecycle metadata (status, version, last-tested, owners, eval scores).

## 9. Initial Risk & Threat Assessment
- **Security threats:** Prompt injection via unvetted skills; leakage of private knowledge; supply-chain risks in dependencies.
- **Technical risks:** Skill format fragmentation; poor evals leading to unreliable agents; version conflicts.
- **Business risks:** Low adoption if skills not immediately useful; maintenance burden on solo engineer.
- **AI/ML-specific considerations:** Hallucination in generated skills; bias in prompts; cost explosion from inefficient skills; alignment with xAI/Grok principles.

## 9. References
- Previous brainstorming notes: Internal team discussion on agent-skills repo (2026-05-26).
- Ultra Lean AI Playbook (Henrik's operating model).
- NORSAIN conventions and governance standards.
- Existing custom agents: Orchestrator, DevSecOps Specialist, etc.

**Approval:** ___________________________ Date: _____________ (Henrik)
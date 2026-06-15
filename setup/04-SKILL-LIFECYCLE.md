# Agent Skill Lifecycle

> **HISTORICAL DOCUMENT — DO NOT USE AS ACTIVE GUIDANCE**
>
> This file was written during project initiation in May 2026 and has been superseded. The lifecycle model, governance structure, ADR references, eval architecture, and tooling described here do not reflect the current state of this repository. Do not update this file. Do not follow its instructions. Refer to PROJECT.md for current scope and skill workflow.

---

**Project:** agent-skills
**Version:** 1.1 | **Status:** Deprecated (superseded by ADR-005)
**Last revised:** 2026-05-26
**Owner:** Henrik (NORSAIN-AI)

## Purpose

Defines the governed lifecycle every skill in this repository must follow. The lifecycle aligns with the Agent Skills Open Standard ([agentskills.io](https://agentskills.io), Anthropic, December 2025) for interoperability and layers NORSAIN-AI governance on top via the `metadata:` extension surface (see [ADR-001](../governance/records/decisions/ADR-001-skill-metadata-schema.md)).

## Lifecycle phases

### 1. Discover

- **Trigger:** A perceived capability gap or "we should build skill X" proposal.
- **Activities:** Run the `gap-analysis-facilitator` skill. Capture concrete agent failure evidence (transcripts, frequency, cost). Audit existing skills in [`../skills/INDEX.md`](../skills/INDEX.md) and external registries (anthropics/skills, agentskills.io clients) before declaring a new gap.
- **Artifacts:** `skills/<category>/<proposed-name>/discover/gap-analysis-YYYY-MM-DD.md` with recommendation (author / extend / document / reject).
- **Gate:** Recommendation is "Author new skill" with documented validation criterion. Owner approval (Henrik) required to advance.
- **Anthropic guidance:** "Identify specific gaps in your agents' capabilities by running them on representative tasks and observing where they struggle" — *Equipping agents for the real world with Agent Skills*, 2025-10-16.

### 2. Create

- **Activities:** Copy [`../templates/SKILL.md.template`](../templates/SKILL.md.template) into `skills/<category>/<skill-name>/SKILL.md`. Fill in every required field. Author the procedural body using the structure that fits the skill type (ordered flow, step-by-step, decision tree, reference checklist). Move source citations to `references/sources.md` and output scaffolds to `assets/`. Do not add `README.md`, `CHANGELOG.md`, or `INSTALLATION.md` inside the skill directory (per ADR-001 / mgechev rule).
- **Artifacts:** `SKILL.md`, `eval.yaml`, and any of `scripts/`, `references/`, `assets/` (flat one-level hierarchy) per Agent Skills Open Standard directory conventions.
- **Gate:** Skill validates against the schema in ADR-001 (parent-dir matches `name`, kebab-case, description 1-1024 chars, all required `metadata` fields present). Initial `status: experimental`, `eval_score: "0.00"`, `security_status: pending-initial-review`.
- **Progressive disclosure budget:** Discovery uses only `name` + `description` (~100 tokens). Activation loads full SKILL.md body (target <5000 tokens). Execution loads `scripts/`, `references/`, `assets/` on demand. Design accordingly.

### 3. Test

- **Activities:** Author `eval.yaml` at the skill root in skillgrade format. Tasks drawn from real failures, 20-50 per skill at first commit, each with reference solution. Layer graders: deterministic shell scripts under `scripts/` for binary correctness, LLM rubric for qualitative process. Isolated single-criterion judges to avoid position / verbosity / self-enhancement bias. Track `n_turns`, `n_total_tokens`, `time_to_last_token` for cost and latency baselines.
- **Security layer:** For skills consuming external input, also author `redteam.yaml` at the skill root for Promptfoo red-team. Minimum coverage: prompt-injection, jailbreak, indirect-prompt-injection-via-skill-file. Multi-turn adaptive probing required (see SkillAttack paper, arxiv:2604.04989, April 2026).
- **Artifacts:** `eval.yaml`, optionally `redteam.yaml`, deterministic graders under `scripts/`.
- **Gate:** `skillgrade --regression --ci --threshold=0.8` passes. Promptfoo red-team has zero critical findings. Full architecture in [ADR-002](../governance/records/decisions/ADR-002-evals-architecture.md).
- **Metrics:** `pass@k` for capability headroom, `pass^k` for regression suites targeting consistency.

### 4. Govern

- **Activities:** Automated CI gates: markdown lint, gitleaks secret scan, `python3 tools/validate-skill-metadata.py --file <path>/SKILL.md` for every changed SKILL.md, skillgrade smoke run, Promptfoo red-team (where applicable). Manual review by owner or trusted agent. Decision Record under `docs/decisions/` for any choice that affects future skills.
- **Artifacts:** Updated ADR (if applicable), PR review trail, CI artifact bundle (eval results, security reports).
- **Gate:** All automated checks green AND at least one human or trusted agent approval. Cost budget check: token spend for full skill regression run must stay within budget (default: $0.50 per regression).
- **Anti-patterns to reject at this gate:** overlapping descriptions with existing skills, wrapper-only bodies with no procedural knowledge, fabricated eval scores, missing reference solutions in eval tasks.

### 5. Version & Package

- **Activities:** Bump `metadata.version` per semver (MAJOR for breaking signature or output contract changes; MINOR for new capability; PATCH for fix or doc-only). Update `metadata.last_tested` to today's date when regression suite last passed. Git tag at repo root: `skills/<category>/<skill-name>/vX.Y.Z`. Register or update the skill in [`../skills/INDEX.md`](../skills/INDEX.md).
- **Artifacts:** Git tag, INDEX.md row, updated `metadata.version` in SKILL.md.
- **Gate:** Tag created with passing CI build.

### 6. Reuse & Integrate

- **Activities:** Reference the skill by path in the consuming agent's configuration (Orchestrator, DevSecOps Specialist, etc.). Add observability: log skill invocations, durations, token counts, outcomes. Surface failures to the monitor phase.
- **Artifacts:** Integration entry in the consuming agent's manifest; usage log entries.
- **Gate:** At least one production agent successfully triggers the skill on real workflow input. Set `metadata.status: active`, `metadata.lifecycle_phase: reuse`.

### 7. Monitor & Iterate

- **Activities:** Periodic regression runs (weekly via scheduled GitHub Action recommended). Track eval drift across model upgrades (Anthropic guidance: "eval saturation" suggests need for new capability suites once regression is 100%). Triage user feedback. Open issues for regressions or new failure modes discovered in production.
- **Artifacts:** Scheduled CI run results stored as GitHub Actions artifacts. Issues with `lifecycle:monitor` label.
- **Gate:** Continuous. Regression-suite drop of more than 10 percentage points from baseline triggers a return to phase 3.

### 8. Retire

- **Activities:** Mark `metadata.status: deprecated`, set `metadata.lifecycle_phase: retire`. Write a migration guide in the skill's directory pointing to its replacement or the runbook that subsumes it. Wait one full lifecycle interval (default: 30 days) before archival. Capture lessons learned in a closing ADR.
- **Artifacts:** Deprecation notice, migration guide, closing ADR.
- **Gate:** Owner approval AND no active consumers (verified by grepping consuming agent configs).

## Lifecycle metadata in SKILL.md

Authoritative schema in [`../templates/SKILL.md.template`](../templates/SKILL.md.template). All NORSAIN-specific fields live inside the `metadata:` block per [ADR-001](../governance/records/decisions/ADR-001-skill-metadata-schema.md). Top-level frontmatter matches the Agent Skills Open Standard exactly.

## Automation and tooling

- **CI/CD:** GitHub Actions in `.github/workflows/lifecycle-gates.yml` runs lint + secret scan today; will add SKILL.md schema validator, skillgrade, and Promptfoo as the first skill matures.
- **Skill registry:** [`../skills/INDEX.md`](../skills/INDEX.md), updated in phase 5.
- **Templates:** [`../templates/SKILL.md.template`](../templates/SKILL.md.template) (canonical schema).
- **Validators:** skillgrade for functional eval, Promptfoo for red-team. Both run in CI per ADR-002.

## Governance

- All phase transitions require their named gate.
- Every significant decision is recorded as an ADR under `governance/records/decisions/`.
- Quarterly lifecycle audit by owner: count skills per phase, identify stalled skills, retire dead ones.

## Source log

- Agent Skills Open Standard, agentskills.io/specification, accessed 2026-05-26
- Anthropic Engineering, *Equipping agents for the real world with Agent Skills*, 2025-10-16
- Anthropic Engineering, *Writing effective tools for agents*, 2025-09-11
- Anthropic Engineering, *Demystifying Evals for AI Agents*, 2026-01-09
- SkillAttack paper, arxiv.org/html/2604.04989v1, April 2026
- OWASP Top 10 for Agentic Applications, December 2025
- skillgrade README, github.com/mgechev/skillgrade, accessed 2026-05-26

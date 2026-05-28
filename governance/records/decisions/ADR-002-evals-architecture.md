# ADR-002: Evals architecture

**Status:** Accepted
**Date:** 2026-05-26
**Deciders:** Henrik (owner), Claude (research)
**Supersedes:** none

## Context

Phase 3 (Test) of the skill lifecycle requires every skill to ship with reproducible evals that gate merge to main. Four named systems were considered: `skillgrade`, Claude Code Skill Creator, Agent Skills Open Standard, and "MCP Judge sub-agent." Plus the broader ecosystem: LangSmith, Langfuse, Promptfoo, OpenAI Evals, Braintrust, Arize Phoenix, Inspect AI.

Research findings (full source log below):

- **skillgrade** (github.com/mgechev/skillgrade, MIT, 493 stars 2026-05-26) is purpose-built for SKILL.md-formatted skills. It reads a colocated `eval.yaml`, supports deterministic shell graders and LLM rubric graders, runs in three presets (`--smoke` 5 trials, `--reliable` 15, `--regression` 30), exits non-zero below threshold, and integrates with GitHub Actions in one `run:` step.
- **Promptfoo** (now part of OpenAI) ships a red-team module with 40+ prompt-injection / jailbreak / data-exfiltration plugins, YAML-configurable, GitHub-Action-native. The SkillAttack paper (arxiv:2604.04989, April 2026) and the OWASP Top 10 for Agentic Applications (December 2025) both identify skill files as a prompt injection vector.
- **Claude Code Skill Creator** is a design-time meta-skill, not an automated regression gate. It complements skillgrade but does not replace it.
- **MCP Judge sub-agent** is not a named tool. It is a pattern (LLM-as-judge inside an MCP-connected harness). The pattern is real; the named product is not.
- **Braintrust, LangSmith, Langfuse, Inspect AI, Arize Phoenix** are all viable for application-layer evals, but each adds infrastructure (SaaS account, dashboards, dataset stores) that exceeds the maturity needs of a Markdown-first solo-operator repo.

The repo's constraints make the choice clear: Markdown-first, GitHub-Actions-driven, no SaaS lock-in, solo operator, must run free or close to it on a budget API key.

## Decision

Adopt a two-layer evals architecture for every skill:

1. **Functional eval layer: skillgrade.** Each skill ships an `eval.yaml` at the skill root, colocated with its `SKILL.md`. CI runs `skillgrade --smoke` on every PR and `skillgrade --regression --ci --threshold=0.8` on push to main. Threshold below 0.8 fails the merge gate.
2. **Security eval layer: Promptfoo red-team.** Each skill that handles untrusted input (any skill consuming external data, MCP responses, or user-provided context) ships a `redteam.yaml` at the skill root. CI runs the Promptfoo red-team plugins relevant to that skill's threat surface (minimum: prompt-injection, jailbreak, indirect-prompt-injection-via-skill-file). The SkillAttack paper documents multi-turn adaptive probing; static single-pass tests are not sufficient.

**Eval design rules** (sourced from Anthropic, "Demystifying Evals for AI Agents," 2026-01-09):

- Tasks drawn from real failures, not hypothetical cases
- 20–50 tasks per skill at first commit; grow with each regression discovered
- Each task has a reference solution to verify the grader is not misconfigured
- Use isolated single-criterion LLM judges (not one judge for all dimensions) to avoid known biases (position, verbosity, self-enhancement)
- Track `n_turns`, `n_total_tokens`, `time_to_last_token` as eval metadata for cost and latency regression detection
- Use `pass@k` for capability suites (low pass rate measures headroom) and `pass^k` for regression suites (near-100% measures consistency)

**Storage:** Eval results are uploaded as GitHub Actions artifacts (`actions/upload-artifact`). No external SaaS storage in the first iteration.

**Future review:** Re-evaluate when (a) skill count exceeds 25 — at which point dashboarding may justify Langfuse self-hosted; or (b) any skill enters customer-facing production — at which point Braintrust's production-trace-to-eval pipeline may justify its cost.

## Consequences

**Positive:**

- Single command to run all skill evals locally: `skillgrade --smoke` per skill directory
- No SaaS dependency in the first iteration
- Threshold-based exit codes make the merge gate unambiguous
- skillgrade is licensed MIT and is purpose-built for the Open Standard format we already adopted in ADR-001
- The two-layer split (functional + security) maps cleanly to the OWASP Top 10 for Agentic Applications

**Negative:**

- skillgrade is maintained by a single contributor (Minko Gechev). Bus-factor risk. Mitigation: skillgrade's surface area is small enough to fork if abandoned.
- Promptfoo is now part of OpenAI. Future independence and pricing are uncertain. Mitigation: the open-source core remains Apache-2.0 and can be pinned to a known-working version.
- LLM-as-judge cost ($0.01–0.10 per eval per Langfuse data) means the regression suite for a 25-skill repository costs ~$0.75–$7.50 per full CI run. Acceptable at current scale; revisit at 50+ skills.

**Neutral:**

- Choosing skillgrade locks the repo's eval format to its `eval.yaml` schema. Migration to another tool would require rewriting eval configs.

## Source log

- skillgrade README, github.com/mgechev/skillgrade, accessed 2026-05-26
- Anthropic, "Demystifying Evals for AI Agents," 2026-01-09, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Anthropic, "Writing effective tools for agents," 2025-09-11
- Promptfoo red-team docs, promptfoo.dev/docs/red-team, accessed 2026-05-26
- SkillAttack paper, arxiv.org/html/2604.04989v1, April 2026
- OWASP Top 10 for Agentic Applications, December 2025 (referenced via Galileo blog, 2026-04-19)
- Braintrust CI/CD evals review, braintrust.dev/articles/best-ai-evals-tools-cicd-2025, 2026-05-21
- Langfuse LLM-as-judge cost data, langfuse.com/docs/evaluation/evaluation-methods/llm-as-a-judge, accessed 2026-05-26
- Gu et al., LLM-as-judge survey, sciencedirect.com/science/article/pii/S2666675825004564, 2026
- AppScale "Five-gate CI pipeline," appscale.blog, 2026-05-06

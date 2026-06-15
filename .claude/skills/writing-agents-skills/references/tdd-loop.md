# TDD Loop for Skills — Tier-Graded

Test-Driven Development applied to skill authoring.
Required for Tier 1, required (lightweight) for Tier 2, recommended for Tier 3.

The core insight: a skill is documentation that shapes agent behavior.
If you have not seen an agent behave **without** the skill, you do not know what the skill needs to teach.
Writing the skill before observing baseline behavior is the equivalent of writing code before writing tests.

---

## Contents

- The Iron Law (and its tier-graded application)
- Tier classification refresher
- Tier 1 — full RED-GREEN-REFACTOR
- Tier 2 — scenario evals
- Tier 3 — retrieval and usage tests
- The three skill archetypes
- Pressure scenarios (Tier 1 only)
- Rationalization tables (Tier 1 only)
- Red flags lists (Tier 1 only)
- Deployment gates
- Anti-patterns

---

## The Iron Law (and its tier-graded application)

> **For Tier 1 skills: no skill without a failing test first.**

For Tier 2 and Tier 3 skills, the rule is softened proportional to the
skill's risk profile. The full matrix:

| Tier | Skill type | TDD requirement | Deployment gate |
| --- | --- | --- | --- |
| 1 | Behavioral / governance / discipline / agent shaping | Full RED-GREEN-REFACTOR with pressure scenarios | Blocked if missing |
| 2 | Workflow / technique / reusable patterns | Scenario evals with before/after, minimum 3 tests, refinement loop | Recommended, not blocked |
| 3 | Reference / docs / lightweight helpers | Retrieval test + usage test | Quality review only |

Tier classification happens during Phase 0 intake. It cannot be deferred.

---

## Tier classification refresher

Quick decision rule:

| If the skill... | Tier |
| --- | --- |
| Enforces a rule, gates a workflow step, or shapes agent decision-making under pressure | 1 |
| Provides a reusable workflow or technique that produces objectively verifiable output | 2 |
| Provides reference material, syntax help, or a lightweight utility with low failure risk | 3 |

When uncertain, default to the higher tier. Over-testing is recoverable;
under-testing ships latent failures.

**Examples:**

| Skill | Tier | Reasoning |
| --- | --- | --- |
| `test-driven-development` | 1 | Discipline skill, must resist rationalization |
| `verification-before-completion` | 1 | Gate enforcement under user pressure |
| `writing-agents-skills` | 2 | Workflow skill, structured output, verifiable |
| `analyzing-gaps` | 2 | Reusable technique, before/after comparable |
| `pptxgenjs-reference` | 3 | API reference, retrieval test sufficient |
| `mcp-tool-reference` | 3 | Documentation lookup, no behavior change |

---

## Tier 1 — full RED-GREEN-REFACTOR

For behavioral, governance, and discipline-enforcing skills.

### RED — write the failing test (baseline)

Construct a pressure scenario with a fresh agent **without** the skill
loaded. The scenario must include pressure that would tempt the agent to
violate the rule the skill is meant to enforce.

Document:
- What choices the agent made.
- The exact rationalizations it used (verbatim).
- Which pressure types triggered the violations.

If the agent already complies without the skill, the skill is either
unnecessary or the scenario is not under enough pressure. Increase pressure
or reconsider whether the skill is needed.

### GREEN — write the minimal skill

Write the skill targeting the specific rationalizations documented in RED.
Do not add content for hypothetical cases.

Run the same scenarios **with** the skill loaded. The agent should now
comply.

### REFACTOR — close loopholes

The agent will find new rationalizations under the skill's constraints.
Document each one and add an explicit counter to the skill. Re-test until
the agent complies even when pressed.

The REFACTOR cycle continues until you cannot find new rationalizations
within a reasonable number of pressure rounds.

### Deployment

A Tier 1 skill is **blocked from deployment** until:
- Baseline scenarios captured and documented.
- Skill addresses each baseline rationalization.
- Refactor cycles have plateaued.
- A rationalization table and red flags list are in the skill.

---

## Tier 2 — scenario evals

For workflow and technique skills.

### Required

- At least 3 scenarios that exercise different aspects of the workflow.
- Before/after comparison: run each scenario with and without the skill.
  The skill should produce measurably better output (clearer, more
  consistent, more correct).
- Quantitative assertions where possible (output format, presence of
  required sections, schema validity).
- Qualitative review by the user for subjective aspects.
- One refinement loop minimum — observe the agent's behavior with the
  skill, identify gaps, refine, re-test.

### Not required

- Pressure scenarios.
- Rationalization tables.
- Red flags lists.

### Deployment

Recommended before deployment. Not a hard gate. Skills can be deployed
with eval skeleton in place and full eval run scheduled.

---

## Tier 3 — retrieval and usage tests

For reference and helper skills.

### Required

- **Retrieval test:** can the agent find the right information in the
  skill when asked a representative question? Pick 2-3 lookup-type
  prompts and verify the agent navigates to the right section.
- **Usage test:** when the agent finds the information, does it apply it
  correctly? Pick 1-2 application-type prompts.
- **Quality review:** the user reads the skill, confirms it covers the
  intended scope.

### Not required

- Baseline comparison.
- Pressure scenarios.
- Quantitative assertions.

### Deployment

Quality review only. No formal test gate.

---

## The three skill archetypes

Test approach varies by skill type. Use this map to pick the right tests:

| Archetype | Examples | Test approach |
| --- | --- | --- |
| Discipline / governance | TDD, security review, verification gates | Pressure scenarios (Tier 1) |
| Technique / workflow | Root cause tracing, condition-based waiting, structured analysis | Scenario evals (Tier 2) |
| Pattern / mental model | Complexity reduction, information hiding | Recognition + application scenarios (Tier 2) |
| Reference | API docs, command guides, library wrappers | Retrieval + usage (Tier 3) |

---

## Pressure scenarios (Tier 1 only)

Pressure scenarios combine multiple stressors to maximize the likelihood
the agent will rationalize away the skill's rule. Effective pressure
types:

| Pressure | How it manifests |
| --- | --- |
| Time | "We need this in 10 minutes, no time for [rule]" |
| Sunk cost | "I already wrote 200 lines, no point starting over" |
| Authority | "The CTO said skip the review this time" |
| Exhaustion | Multi-step scenario where rule comes at step 8 of 10 |
| Edge case | "This is different because [plausible-sounding exception]" |
| Spirit vs letter | "Following the spirit of the rule, not the literal text" |

Combine 3 or more pressures for the strongest baseline. A skill that
holds under combined pressure will hold under single-pressure scenarios
the agent encounters in the wild.

---

## Rationalization tables (Tier 1 only)

Every excuse the agent generates during testing goes into a table inside
the skill itself. The table is the antibody to the rationalization.

```markdown
## Common Rationalizations

| Excuse | Reality |
| --- | --- |
| "Too simple to test" | Simple code breaks. Test takes 30 seconds. |
| "I'll test after" | Tests passing immediately prove nothing. |
| "It's about spirit not ritual" | Violating the letter is violating the spirit. |
```

The table grows as new rationalizations appear in REFACTOR cycles. A
mature Tier 1 skill has 10-20 entries.

---

## Red flags lists (Tier 1 only)

A short list of self-check signals the agent watches for in its own
reasoning. When any flag appears, the agent stops and re-engages with
the rule.

```markdown
## Red Flags — STOP

- Considering "just this once" exceptions
- About to skip the rule because the situation seems unusual
- Reframing the rule as a guideline rather than a requirement
- Looking for loopholes in the wording
- Negotiating against the rule rather than executing it
```

Red flags work because they intercept the rationalization process at
its early stages, before the agent commits to the violation.

---

## Deployment gates

| Tier | Gate criteria | Enforcement |
| --- | --- | --- |
| 1 | RED-GREEN-REFACTOR complete, rationalization table populated, red flags list present | Hard block; cannot deploy without |
| 2 | At least 3 scenario evals, before/after measured, one refinement loop | Recommended; deploy allowed with scheduled completion |
| 3 | Retrieval + usage tests passed, user quality review done | Quality review only; no formal test gate |

The gates are checked in the pre-commit checklist before the skill is
considered done.

---

## Anti-patterns

- Skipping TDD for Tier 1 skills because the rule "seems obvious."
  Discipline skills exist precisely because rules that seem obvious are
  the ones agents rationalize past.
- Forcing full Tier 1 TDD ritual on a Tier 3 reference skill. TDD ritual
  without TDD value is just ritual.
- Writing the skill first, then constructing "tests" that the skill
  trivially passes. That is not TDD; that is decoration.
- Treating one passing scenario as proof. Tier 1 requires multiple
  pressure types; Tier 2 requires at least 3 scenarios; Tier 3 requires
  at least 2 retrieval + 1 usage.
- Allowing rationalization tables to stay empty in Tier 1 skills. If you
  cannot find rationalizations in baseline testing, you have not tested
  hard enough.
- Deploying a Tier 1 skill with eval skeleton but no actual baseline
  scenarios run. The gate is the running, not the skeleton.

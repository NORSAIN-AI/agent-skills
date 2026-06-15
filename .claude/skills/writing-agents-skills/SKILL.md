---
name: writing-agents-skills
description: >
  Creates, reviews, and refactors Claude skills for the NORSAIN ecosystem,
  including SKILL.md files, frontmatter, descriptions, triggers, and skill
  structure. Use when the user wants to write, create, draft, improve, fix,
  review, or refactor a skill or SKILL.md, including requests like "write a
  new skill", "create a skill", "fix this skill description", "lag en ny
  skill", "skriv en skill", "forbedre denne skillen", or "fikse triggerne".
---
 
# writing-agents-skills
 
A **skill** is a reference guide for proven techniques, patterns, or tools. Skills help future Claude instances find and apply effective approaches.
**Skills are:** Reusable techniques, patterns, tools, reference guides
**Skills are NOT:** Narratives about how you solved a problem once

## Contents
 
- [Overview](#overview)
- [Quick Start](#quick-start)
- [Mode Dispatcher](#mode-dispatcher)
- [Workflow Selection (within Mode B)](#workflow-selection-within-mode-b)
- [The Five Quality Decisions](#the-five-quality-decisions)
- [Tier Classification and TDD Rigor](#tier-classification-and-tdd-rigor)
- [Surface Matrix](#surface-matrix)
- [References](#references)
- [Workflows](#workflows)
- [Assets](#assets)
- [Anti-patterns](#anti-patterns)
---
 
## Overview
 
This skill produces and maintains other skills.

- Jumping to drafting on insufficient input.
- Defaulting to high degrees of freedom everywhere without thinking.
- Writing descriptions that summarize the workflow (which causes the agent to skip the body).
- Premature or absent structural splitting.
- Conflating modes (operational stance) with workflows (approach within a mode).
- Skipping baseline behavior testing for discipline-enforcing skills.

The skill targets the NORSAIN-AI skill ecosystem under `~/.claude/skills/` and follows the Agent Skills specification with NORSAIN-specific conventions layered on top.

---
 
## Quick Start
 
1. Determine **mode** (A, B, or C) — see Mode Dispatcher below.
2. Run **Phase 0 — Collect & Gather** using `references/collecting-context.md`.
3. For Mode B: pick the **workflow** based on input maturity — see Workflow Selection below.
4. Run the chosen workflow file (in `workflows/`).
5. The workflow finalizes the **Five Quality Decisions**.
6. Execute per **tier-graded TDD rigor**, starting SKILL.md drafting from `assets/skill-template.md` (canonical scaffold; deviations require a Decisions Log entry — see `assets/template-usage.md`).
7. Run the **Final Review** workflow against the comprehensive quality checklist. No skill is delivered without passing final review.

## Entry Workflow

Every invocation of writing-skills starts here.
This is the operational workflow embedded in SKILL.md itself — it runs **before** any mode or sub-workflow is chosen.
Do not skip to the Mode Dispatcher without completing this entry workflow first.

### Step 1 — Run universal intake

Load `references/collecting-context.md` and execute its 7-step intake protocol in order:

1. **Context inventory** — enumerate every available context source (user prompt, attached files, URLs, conversation history, user memories, repository context).
2. **Input volume assessment** — classify the input as `thin`, `medium`, or `heavy`. This determines how heavily to ask versus assume.
3. **File parsing protocol** — read every attached file. Never infe content from filenames alone.
4. **Existing skill scan** — search `~/.claude/skills/` for naming conflicts and scope overlap with the proposed work.
5. **Gap analysis** — mark every required dimension (trigger, scope, tier, surface, output) as present, partial, or missing.
6. **Batched clarification** — if gaps remain, ask 2-4 questions together via `ask_user_input_v0`. Never ask one question at a time across multiple turns.
7. **Mode and workflow confirmation** — verify which mode the user is actually in, and (for Mode B) which workflow matches the input maturity.

**Produce:** the structured `Intake Summary` documented at the end of `collecting-context.md`.
This summary is the universal input to every downstream workflow.

### Step 2 — Confirm tier classification

Based on the Intake Summary, classify the work into a tier using `references/tdd-loop.md`:

| Tier | Skill type |
| --- | --- |
| 1 | Behavioral / governance / discipline / agent-shaping |
| 2 | Workflow / technique / reusable pattern |
| 3 | Reference / docs / lightweight helper |

When uncertain, default to the higher tier. Add the tier with reasoning
to the Intake Summary.

### Step 3 — Route to the chosen workflow

Use the confirmed Mode + Workflow from Step 1 to load the right workflow
file:

| Mode + Workflow | File |
| --- | --- |
| Mode A (audit fix) | `workflows/mode-a-fixing.md` |
| Mode B brainstorming | `workflows/mode-b-brainstorming.md` |
| Mode B outlining | `workflows/mode-b-outlining.md` |
| Mode B creating | `workflows/mode-b-creating.md` |

If the chosen workflow is not yet implemented (Mode C maintaining,
Mode B extracting, etc.), tell the user this is Phase 2/3 scope and
stop.

### Step 4 — Hand off Intake Summary

- The chosen workflow file inherits the Intake Summary as its primary input.
- The workflow does **not** re-run the universal intake.
- Its Phase 0 performs only the workflow-specific verification that builds on the Intake Summary (e.g., audit report existence for Mode A, Skeleton completeness for Mode B creating).

If a workflow file is invoked directly without going through this Entry Workflow first, its Phase 0 must trigger the entry intake before proceeding.

---

## Mode Dispatcher
 
Pick the operational stance first.
 
| User signal | Mode | Workflow file |
| --- | --- | --- |
| Audit report exists, FAILs to clear | A — Fixing | `workflows/mode-a-fixing.md` |
| User wants a new skill | B — Creating | See Workflow Selection below |
| User wants to update/refactor an existing skill | C — Maintaining | (Phase 2 — not yet available) |
 
If the request is ambiguous, ask one targeted clarification question before proceeding.
Common ambiguity: 
- *"create a skill for X"* may mean brainstorming a vague idea (Mode B brainstorming workflow), extending an existing skill (Mode C), or full creation from a clear spec (Mode B creating workflow).
 
---
 
## Workflow Selection (within Mode B)
 
After Phase 0 intake reveals what the user actually has, route to the right workflow:
 
| User situation | Workflow | File |
| --- | --- | --- |
| Vague idea, no clear scope | brainstorming | `workflows/mode-b-brainstorming.md` |
| Clear scope, no structure | outlining | `workflows/mode-b-outlining.md` |
| Clear scope and structure | creating | `workflows/mode-b-creating.md` |
| Need to pull skill from session/repo | extracting | (Phase 2 — not yet available) |
 
Workflows can chain naturally:
 
- `brainstorming → outlining → creating` (full pipeline from a vague idea)
- `outlining → creating` (user arrives with scope)
- `creating` standalone (user arrives with skeleton)

When chaining, each workflow ends with a handoff package that the next workflow consumes.
Handoff is currently **light** — a structured note in the workflow's final output, not a separate artifact file.
 
---
 
## TDD Mapping for Skills

Writing a skill IS Test-Driven Development applied to documentation. The
cycle maps cleanly:

| TDD Concept | Skill Creation |
| --- | --- |
| **Test case** | Pressure scenario with subagent |
| **Production code** | Skill document (SKILL.md) |
| **Test fails (RED)** | Agent violates rule without skill (baseline) |
| **Test passes (GREEN)** | Agent complies with skill present |
| **Refactor** | Close loopholes while maintaining compliance |
| **Write test first** | Run baseline scenario BEFORE writing skill |
| **Watch it fail** | Document exact rationalizations agent uses |
| **Minimal code** | Write skill addressing those specific violations |
| **Watch it pass** | Verify agent now complies |
| **Refactor cycle** | Find new rationalizations → plug → re-verify |

The entire skill creation process follows RED-GREEN-REFACTOR.
The strength with which this cycle is enforced varies by tier — see below and `references/tdd-loop.md` for the full tier-graded methodology.
 
---
 
## Tier Classification and TDD Rigor
 
Every skill is classified into one of three tiers during Phase 0. The tier determines how strictly TDD applies.
The full methodology is in `references/tdd-loop.md`.
 
| Tier | Skill type | TDD requirement | Deployment gate |
| --- | --- | --- | --- |
| 1 | Behavioral / governance / discipline / agent-shaping | Full RED-GREEN-REFACTOR with pressure scenarios, rationalization table, red flags list | **Blocked** if missing |
| 2 | Workflow / technique / reusable patterns | Scenario evals with before/after, minimum 3 tests, one refinement loop | Recommended, not blocked |
| 3 | Reference / docs / lightweight helpers | Retrieval + usage tests, quality review | Quality review only |
 
**Examples:**
 
- Tier 1: `test-driven-development`, `verification-before-completion`, `security-review`.
- Tier 2: `writing-skills` itself, `analyzing-gaps`, `auditing-mas-architecture`.
- Tier 3: `pptxgenjs-reference`, `mcp-tool-reference`, syntax guides.

When uncertain, default to the higher tier. Over-testing is recoverable; under-testing ships latent failures.
 
---
 
## References
 
| File | Load when |
| --- | --- |
| `references/collecting-context.md` | Phase 0 intake (every workflow) |
| `references/degrees-of-freedom.md` | Finalizing Decision 1 |
| `references/naming-conventions.md` | Finalizing Decision 2 |
| `references/writing-descriptions.md` | Finalizing Decision 3 |
| `references/progressive-disclosure.md` | Finalizing Decision 4 |
| `references/workflows-architecture.md` | Finalizing Decision 5, designing workflow files |
| `references/tdd-loop.md` | Tier classification and TDD setup |
 
---
 
## Workflows
 
| File | Type | Purpose |
| --- | --- | --- |
| `workflows/mode-a-fixing.md` | Mode A | Resolve specific FAILs from an audit report, minimum change only |
| `workflows/mode-b-exploring.md` | Mode B | Explore vague ideas, produce Confirmed Scope or No-Go verdict |
| `workflows/mode-b-outlining.md` | Mode B | Translate Confirmed Scope into Skeleton with partial Decisions |
| `workflows/mode-b-creating.md` | Mode B | Draft full skill on disk from Skeleton, finalize all Decisions |
| `workflows/mode-c-maintaining.md` | Mode C | Refactor or update an existing skill with minimum-diff principle |
| `workflows/final-review.md` | Quality check | Run comprehensive quality checklist; mandatory terminal step before any skill is delivered |
 
### Quality check (Final Review)
 
`final-review.md` is invoked at the end of any workflow that modifies a skill on disk (Mode A `fixing`, Mode B `creating`, Mode C `maintaining`).
It is not chosen via the Mode Dispatcher — it is invoked automatically as the universal delivery gate.
 
`brainstorming` and `outlining` do not produce files on disk and do not chain to `final-review` — they hand off to the next workflow in the Mode B chain instead.
 
Mode C splitting workflow, Mode B extracting workflow, and additional quality workflows (auditing, evaluating) are planned for Phase 2 and Phase 3.
 

## Assets
 
| File | Purpose |
| --- | --- |
| `assets/skill-template.md` | Canonical SKILL.md scaffold. Required starting point for every new skill in Mode B creating. |
| `assets/template-usage.md` | Rules for using `skill-template.md`: required vs optional sections, deviation protocol, retrofit policy. |
| `assets/skill-quality-checklist.md` | Comprehensive 12-category checklist covering frontmatter, structure, references, workflows, evals, TDD, and compliance. Loaded by `workflows/final-review.md`. |
 
Future Phase 2 assets will include workflow templates, reference templates, and an evals.json template.
 
---

## Anti-patterns
 
- Writing files before explicit GO. The GO checkpoint is the protection against acting on misunderstood input.
- Conflating modes and workflows. Modes are operational stances; workflows are approaches within a mode.
- Skipping Phase 0 because "the request seems clear." Clarity is often illusory until the intake protocol confirms it.
- Defaulting to high freedom everywhere without recording the decision.
- Summarizing the skill's workflow in its description. The agent will follow the description and skip the body.
- Inlining a 600-line skill in SKILL.md. Pick a progressive disclosure pattern.
- Splitting a 100-line skill into multiple files. Premature structure hurts more than it helps.
- Creating a `workflows/` directory for what is really one linear flow.
- Treating the Five Quality Decisions as a formality. Each decision has consequences for how the skill behaves and is maintained.
- Skipping TDD for Tier 1 skills. The deployment gate exists for a reason.
- Modifying skills marked as external-origin (`chainTo`, `validate`, `retrieval`, `pathPatterns`, `bashPatterns` in frontmatter).
- Refactoring beyond the specific FAIL in Mode A. Scope creep breaks Mode A's minimum-change discipline.
- Skipping `final-review` because "the skill looks fine." Final review is mandatory for every skill that touches disk. No exceptions.
- Treating final-review's BLOCKED status as a warning to acknowledge. BLOCKED means BLOCKED — the skill is not delivered until the items are fixed.
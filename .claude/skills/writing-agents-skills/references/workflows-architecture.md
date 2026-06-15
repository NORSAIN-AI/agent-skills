# Workflows Architecture

How to decide when a skill needs its own `workflows/` directory and how to design distinct workflows that the agent can choose between.

---

## Contents

- Modes versus workflows: the critical distinction
- When to use a workflows/ directory
- Workflow structure
- Workflow selection in SKILL.md
- Workflow chaining
- Handoff between workflows
- Sharing references across workflows
- Examples
- How to make this decision explicitly
- Anti-patterns

---

## Modes versus workflows: the critical distinction

These two concepts are often conflated. They are not the same.

| Concept | Definition | Where it lives |
| --- | --- | --- |
| **Mode** | The operational stance — what the agent is *doing* with the skill ecosystem. | Decision tree in `SKILL.md` |
| **Workflow** | The approach within a mode — *how* the agent moves from input to output. | Individual file in `workflows/` |

**Modes** for a typical skill-management meta-skill:
- Mode A — Fix audit FAILs
- Mode B — Create new skill
- Mode C — Maintain existing skill

**Workflows** within Mode B (depending on input maturity):
- `exploring` — vague idea, exploration
- `outlining` — clear scope, no structure
- `creating` — clear structure, ready to draft
- `extracting` — pull skill from existing artifacts (session, repo)

A user invoking the skill with "I think I want a skill for X" is in **Mode
B**, **`exploring` workflow**. A user invoking the skill with a full
specification and approved scope is in **Mode B**, **`creating` workflow**.

The mode says what type of operation. The workflow says which approach.

---

## When to use a workflows/ directory

Add `workflows/` to your skill when at least one of these is true:

| Signal | Implication |
| --- | --- |
| Two or more genuinely distinct execution paths | Each path becomes a workflow file |
| Each path is >50 lines on its own | Inlining all paths bloats SKILL.md |
| Paths share inputs but differ in flow | A dispatcher in SKILL.md routes to the right workflow |
| User invocations cluster into recognizable types | The cluster types become workflow names |

Do **not** use `workflows/` when:

- The skill has one linear flow.
- Multiple "modes" really differ only in a parameter, not in flow.
- The workflows are short (<30 lines each) and trivially fit inline.
- The branching is by subject matter, not by approach (use Pattern 4
  domain split in `progressive-disclosure.md` instead).

---

## Workflow structure

Every workflow file follows the same shape:

```markdown
# Workflow: [Mode]-[Workflow Name]

## Purpose
[One paragraph: when this workflow runs, what it produces]

## Inputs
[What the workflow expects to receive — from user or from upstream workflow]

## Phases

### Phase 0 — Collect & Gather
[Load references/collecting-context.md, do the intake protocol]

### Phase 1 — [Workflow-specific phase]
[Steps]

### Phase 2 — [Workflow-specific phase]
[Steps]

### Phase N — Present for GO
[Stop, present plan, wait for GO]

## Outputs
[What this workflow produces — for the user, or as handoff to next workflow]

## Handoff (if part of a chain)
[What the next workflow needs as input from this one]

## Anti-patterns
[Things specific to this workflow that go wrong]
```

This shape makes workflows comparable and predictable. Diverging from it
without reason hurts maintainability.

---

## Workflow selection in SKILL.md

`SKILL.md` opens with a workflow selector. After Phase 0 intake reveals
the user's situation, the selector routes to the right workflow file.

**Pattern:**

```markdown
## Workflow Selection

After completing Phase 0 (Collect & Gather, see
`references/collecting-context.md`), pick the workflow that matches the
user's situation:

| User situation | Workflow | File |
| --- | --- | --- |
| Vague idea, no clear scope | exploring | `workflows/mode-b-exploring.md` |
| Clear scope, no structure | outlining | `workflows/mode-b-outlining.md` |
| Clear scope and structure | creating | `workflows/mode-b-creating.md` |
| Audit report with FAILs | fixing | `workflows/mode-a-fixing.md` |
```

The selector is a table, not prose. Tables are scannable; prose forces
the agent to parse for the right branch.

---

## Workflow chaining

Workflows can chain when the user starts upstream and progresses through
the lifecycle:

```text
exploring  →  outlining  →  creating
extracting     →  outlining  →  creating
auditing       →  fixing
auditing       →  maintaining
maintaining    →  splitting
```

Chaining is not mandatory. A user with a fully-specified skill goes
straight to `creating` and never touches `exploring` or `outlining`.

When chaining naturally applies, the upstream workflow ends with a
handoff that the downstream workflow consumes.

---

## Handoff between workflows

Workflows in a chain must agree on what flows between them. Each
workflow's output schema is the next workflow's input schema.

**`exploring` produces:**
- A `Confirmed Scope` block: the agreed-upon what + when + boundaries.
- A `Go-or-No-Go` verdict: should this become a skill at all?

**`outlining` consumes** `Confirmed Scope` and **produces:**
- A `Skeleton` block: proposed file structure, section outline, target
  lengths.

**`creating` consumes** `Skeleton` (or, if no chain, builds its own) and
**produces:**
- The full skill on disk.
- A `Decisions Log` with all 5 Quality Decisions filled out.

For Fase 1 of `writing-agents-skills`, handoff is **light** — a short structured
note in the workflow's final output, not a separate artifact file. If
cross-session continuity becomes important, future phases can formalize
handoffs as artifact files stored alongside the skill.

---

## Sharing references across workflows

Workflow files reference shared knowledge in `references/`. Every
workflow's Phase 0 loads `references/collecting-context.md`. Quality
decisions in workflow files load `references/degrees-of-freedom.md`,
`references/naming-conventions.md`, and so on.

This keeps workflow files focused on **flow** and reference files
focused on **content**. A workflow file describes *what to do*; a
reference file describes *what to know*.

---

## Examples

### Skill that needs `workflows/` directory

`writing-agents-skills` itself:
- Three modes (A, B, C).
- Mode B has three workflows (exploring, outlining, creating).
- Mode A has one workflow (fixing) but more are coming in Phase 2.
- Total: at least four workflow files at minimum scope.

Inlining all of this in SKILL.md would produce a 1500+ line file. Workflow
split is the only sensible pattern.

### Skill that does not need `workflows/` directory

`naming-conventions-checker`:
- One mode: check a proposed name against the rules.
- One workflow: validate, report violations, suggest fixes.
- Total: SKILL.md under 100 lines, no branching.

Inline is correct.

### Skill that should use Pattern 4 (domain split), not workflows

`querying-warehouse`:
- One mode: write SQL queries.
- One workflow: read schema, draft query, validate, return result.
- Branches by domain: finance, sales, product, marketing — each has its
  own schema and conventions.

This is domain branching, not workflow branching. Use `references/finance.md`,
`references/sales.md`, etc. — Pattern 4 from `progressive-disclosure.md`.

---

## How to make this decision explicitly

In every Mode B workflow, when filling out the 5 Quality Decisions log,
record:

```markdown
### Decision 5: Workflow Architecture

Workflows directory needed: [yes | no]

If yes:
  Workflow files planned:
  - workflows/[name].md (mode [X], purpose: [...])
  - workflows/[name].md (mode [X], purpose: [...])

  Workflow selector goes in SKILL.md: [confirmed]

  Chaining: [list of natural chains, or "no chains expected"]

  Handoff style: [light note in plan | structured artifact files]

If no:
  Reasoning: [why one inline flow is sufficient]
```

---

## Anti-patterns

- Conflating modes and workflows. They live at different levels.
- Creating a `workflows/` directory with only one workflow file. Just
  inline it.
- Using `workflows/` for domain branching. Domain branching belongs in
  references with Pattern 4.
- Workflow files that load other workflow files (transitive chaining
  through filesystem). The agent loses the thread.
- Workflow names that are too abstract to map onto user signals
  (`pipeline-flow-A`, `process-variant-2`).
- Skipping the workflow selector in SKILL.md. Without it, the agent
  cannot route between workflows.
- Mismatched input/output schemas between chained workflows. The
  upstream workflow's output must literally match what the downstream
  workflow's Phase 0 expects.

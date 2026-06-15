# Workflow: Mode B — Exploring

## Purpose

Helps a user decide whether a vague idea or observed pattern should become
a skill at all, and if so, what its scope should be. This is the upstream
workflow when the user has thin input or is unsure what they want.

This workflow does **not** produce a skill. It produces a Confirmed Scope
or a Go/No-Go verdict that downstream workflows can act on.

---

## Inputs

- A vague request, observation, or pattern from the user.
- Optionally: session history, attached files, repository context that
  hints at a candidate skill.

Typical triggers:

- "I think there might be a skill in this..."
- "I keep doing X manually, should we automate?"
- "Look at this session — is there a reusable pattern here?"
- "I'm not sure what skill we need but something is missing."

---

## Outputs

- A **Go/No-Go verdict** on whether to build a skill at all.
- If Go: a **Confirmed Scope** that the user has reviewed and agreed to,
  ready as input to `outlining` workflow.
- If No-Go: a short note explaining why (already covered, too narrow,
  too broad, not a skill-shaped problem).

---

## Phases

### Phase 0 — Verify workflow-specific inputs

Universal intake is already complete via the **Entry Workflow** in
SKILL.md, which loaded `references/collecting-context.md` and produced
the **Intake Summary**. Do not re-run the universal protocol.

If this workflow was invoked directly without Entry Workflow running
first, trigger the Entry Workflow before proceeding.

Build on the Intake Summary with these exploring-specific notes:

- The user does **not** know what they want yet. Resist the urge to ask
  architectural questions. Architecture comes later.
- Re-check the existing skill scan from Entry Workflow — the observation
  may already be covered by an existing skill the user has forgotten
  about.
- Note that for exploring, the Intake Summary's "Gap analysis" is
  expected to show most dimensions as `missing` — that is the normal
  starting point for this workflow.

**Augment the Intake Summary** with emphasis on "what we have to work
with" — the raw materials available for pattern recognition.

### Phase 1 — Pattern recognition

Look at what the user has provided and identify candidate patterns:

- Repeated workflows in the session history
- Recurring tasks in the attached artifacts
- Manual steps the user mentions doing
- Cross-cutting concerns that touch multiple parts of the user's work

For each candidate pattern, write a one-sentence description: *"a skill
that helps the user [do X] when [Y situation arises]."*

Aim for 2-5 candidate patterns. Resist generating dozens; quality over
quantity.

### Phase 2 — Evaluate each candidate

For each pattern candidate, evaluate:

| Question | If no... |
| --- | --- |
| Is this reusable across many invocations? | Drop — one-off, not a skill |
| Can the trigger be described unambiguously? | Drop — will not activate reliably |
| Does it require knowledge the agent does not have natively? | Drop — agent can do it without a skill |
| Is it different from existing skills in the user's library? | Route to Mode C (maintain existing instead) |
| Does it pass the "would I want this in three months?" test? | Drop — temporary need, not a skill |

Apply the questions to each candidate. The survivors are the real
options.

### Phase 3 — Present options for user decision

Present surviving candidates to the user:

- For each: name suggestion, scope sentence, evaluation summary,
  trade-offs.
- Recommend one as the primary candidate.
- Note any candidate that should route to Mode C (extend an existing
  skill) instead.

Use `ask_user_input_v0` to ask the user which candidate (if any) to
pursue. Options should include "none of these — let's keep exploring"
and "none of these — drop the topic."

### Phase 4 — Confirm scope or close out

**If the user picks a candidate:**

Draft a Confirmed Scope block:

```markdown
## Confirmed Scope

Name (working): [proposed gerund-form name]
What it does: [one sentence]
When to use: [trigger conditions, 2-3 examples of user phrasings]
In scope: [bulleted list of what the skill covers]
Out of scope: [bulleted list of what the skill explicitly does not cover]
Tier (initial estimate): [1, 2, or 3 with brief reasoning]
Existing skill conflicts: [list from Phase 0 or "none"]
```

Present this to the user. Get explicit agreement on each line.

**If the user picks "none":**

Write a short note explaining the No-Go verdict and any candidates worth
revisiting later. Stop.

### Phase 5 — Handoff or stop

If Confirmed Scope was agreed to, present the natural next step:

> "Confirmed Scope ready. Suggested next workflow: `outlining` to
> structure the skill, or `creating` if you already have a structure
> in mind."

The user decides whether to chain immediately or stop here. If they
chain, the Confirmed Scope passes as input to the next workflow.

If No-Go, the workflow ends with the No-Go note.

---

## Constraints

- **No skill design decisions** in this workflow. No architectural
  choices, no descriptions, no file structure planning.
- **No file writes.** This workflow produces text outputs only.
- **No quality decisions log.** The 5 Quality Decisions are filled in
  during `outlining` and `creating`.
- **Always recommend dropping** if no candidate clearly justifies a
  skill. Skills that should not exist degrade the ecosystem.

---

## Handoff (if chaining)

Output for downstream `outlining` workflow:

```markdown
## Exploring Handoff

Confirmed Scope: [verbatim block from Phase 4]
Exploring context: [one paragraph summarizing why this scope was
chosen over alternatives]
Decisions deferred: [list of architecture decisions explicitly NOT made
in this workflow — to be handled in outlining or creating]
```

If not chaining (user wants to think before continuing), save the
Confirmed Scope in the conversation for later retrieval.

---

## Anti-patterns

- Skipping Phase 0 because "the user is vague — no point in inventory."
  The opposite: vague input demands heavier intake to find the signal.
- Generating 10+ candidates to "show options." Quality over quantity.
  Maximum 5.
- Starting to design (naming style, file structure, references) before
  the user has agreed to a Confirmed Scope.
- Saying "yes" to building a skill when the right answer is "this
  belongs in CLAUDE.md instead" or "the agent already does this well
  without a skill."
- Skipping the existing-skill conflict check. Exploring a skill that
  duplicates an existing one is the most common waste in this workflow.
- Letting the user pick a candidate without making the trade-offs
  explicit. The user's choice should be informed.

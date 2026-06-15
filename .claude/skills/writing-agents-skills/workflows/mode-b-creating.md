# Workflow: Mode B — Creating (Skeleton to Full Skill)

## Purpose

Drafts the full skill on disk from an agreed Skeleton. This is the
downstream workflow in the natural chain
`exploring → outlining → creating`, and the most common entry point
when the user already knows what they want and how it should be
structured.

This workflow finalizes all 5 Quality Decisions, runs the tier-appropriate
TDD loop, and produces the actual files in the skill directory.

---

## Inputs

Either:

- A Skeleton handoff from `outlining` (with Confirmed Scope and Partial
  Decisions Log).
- A user-provided full specification that contains: Confirmed Scope,
  Skeleton, and at least the naming and progressive disclosure decisions
  pre-made.

If a Skeleton is missing, route back to `outlining` or `exploring`.
Creating cannot draft against an undefined structure.

---

## Outputs

- The complete skill on disk at `~/.claude/skills/<name>/`.
- A full **Decisions Log** with all 5 Quality Decisions recorded.
- For Tier 1: baseline RED scenarios + GREEN verification + rationalization
  table + red flags list inside the skill.
- For Tier 2: at least 3 scenario evals in `evals/evals.json`.
- For Tier 3: retrieval + usage test cases.
- A short build report listing files written and line counts.

---

## Phases

### Phase 0 — Verify workflow-specific inputs

Universal intake is already complete via the **Entry Workflow** in
SKILL.md, which loaded `references/collecting-context.md` and produced
the **Intake Summary**. Do not re-run the universal protocol.

If this workflow was invoked directly without Entry Workflow running
first, trigger the Entry Workflow before proceeding.

Build on the Intake Summary with these creating-specific verifications:

- Verify the Skeleton is complete and matches the Confirmed Scope.
- Verify the tier classification is recorded (or assign it now using
  `references/tdd-loop.md` if missing).
- Verify no skill of this name exists at the target path.
- Check write permissions on the target directory.

**Augment the Intake Summary** with: Skeleton-completeness confirmation,
target-path availability, and any blocking issues that would prevent
file writes.

### Phase 1 — Finalize remaining Quality Decisions

#### Decision 1: Degrees of Freedom

Load `references/degrees-of-freedom.md`.

For each section in the Skeleton, decide the freedom level. Record:

```markdown
### Decision 1: Degrees of Freedom

| Section | Freedom level | Reasoning |
| --- | --- | --- |
| [section name] | high/medium/low | [why] |
```

Match levels to fragility. Default to higher freedom for creative
sections, lower for fragile operations.

#### Decision 3: Description

Load `references/writing-descriptions.md`.

Draft the description. It must:

- Be third person, imperative.
- Combine what + when.
- Be pushy enough to trigger but not so broad it false-activates.
- Avoid summarizing the workflow itself.
- Stay under 1024 characters.

Record the final text in the Decisions Log with the trigger verification
plan (full eval for Tier 1/2, quick check for Tier 3).

#### Verify Decisions 2, 4, 5 (from Skeleton)

If outlining handed off Decisions 2, 4, 5, copy them into the full
Decisions Log unchanged. If they were not finalized upstream, finalize
them now using the same references that `outlining` uses.

### Phase 2 — Tier-appropriate TDD setup

Load `references/tdd-loop.md`.

Based on the confirmed tier:

**Tier 1:**
- Design 2-3 pressure scenarios that would tempt the agent to violate
  the skill's rule.
- Run baseline (RED) — invoke a fresh agent without the skill and
  document its rationalizations verbatim.
- The rationalization log becomes input to Phase 3 (drafting); the skill
  must explicitly counter each baseline rationalization.

**Tier 2:**
- Design at least 3 scenarios that exercise different aspects of the
  workflow.
- For each, write expected output description.
- Defer baseline-with-skill runs to Phase 4.

**Tier 3:**
- Write 2-3 retrieval prompts (looking up information in the skill).
- Write 1-2 usage prompts (applying what was found).
- Defer runs to Phase 4.

### Phase 3 — Present plan for GO

Present the full plan:

- Intake Summary (from Phase 0).
- Complete Decisions Log (all 5 Quality Decisions).
- Skeleton (from upstream).
- TDD plan (from Phase 2) including baseline rationalizations for Tier 1.
- File list with target paths and estimated line counts.

Wait for explicit GO. Do not write any files.

### Phase 4 — Draft and write files

Once GO is received:

1. Create the skill directory.
2. Create subdirectories (`workflows/`, `references/`, `assets/`,
   `scripts/`, `evals/`) only if they will be used.
3. Write reference files first (workflows reference them).
4. Write workflow files (if Pattern 3).
5. Write SKILL.md last (it references everything else). Start from
   `assets/skill-template.md` — it is the canonical scaffold. Removing
   REQUIRED sections, reordering sections, or changing canonical
   frontmatter style is a deviation that must be recorded in the
   Decisions Log per `assets/template-usage.md`.
6. Write `evals/evals.json` with the scenarios from Phase 2.
7. Re-read each file from disk after writing to verify it took effect.

Write files in chunks if any single file exceeds 100 lines; do not try
to write 500 lines in one call.

For Tier 1, the body must include:

- A **rationalization table** populated with the baseline rationalizations
  from Phase 2.
- A **red flags list** for self-check.
- Explicit counters to each baseline rationalization in the relevant
  sections.

### Phase 5 — Run tests

**Tier 1:**
- Re-run the pressure scenarios **with** the skill loaded. Verify the
  agent now complies.
- If new rationalizations emerge, document them, add counters to the
  skill, re-test. Loop until rationalizations plateau.

**Tier 2:**
- Run each scenario with and without the skill.
- Compare outputs. The skill should produce measurably better output.
- Note any scenario where the skill underperforms or fails.

**Tier 3:**
- Run the retrieval and usage prompts. Verify the agent finds and
  applies the right information.

### Phase 6 — Review

For the completed skill:

- Read SKILL.md from disk and confirm it is under 500 lines.
- Confirm frontmatter validates (name conforms, description under 1024
  characters, no XML tags).
- Confirm all references are one level deep, no transitive chains.
- Confirm references over 100 lines have a table of contents.
- Confirm directory name matches frontmatter `name`.
- Confirm the Decisions Log is saved (either as part of the build report
  or as an asset).
- For Tier 1: deployment gate check — RED-GREEN-REFACTOR complete and
  documented.

Produce the build report:

```markdown
## Build Report

Skill: [name]
Path: [absolute path]
Tier: [1/2/3]

Files written:
- SKILL.md ([N] lines)
- workflows/[file].md ([N] lines)
- references/[file].md ([N] lines)
- ...

Decisions Log: [saved to / inline in report]

TDD outcome:
- Tier 1: baseline rationalizations [N], counters added [N], refactor cycles [N]
- Tier 2: scenarios run [N/N], improvements observed [yes/no]
- Tier 3: retrieval passed [yes/no], usage passed [yes/no]

Deployment gate: [passed / blocked because of X]
```

### Phase 7 — Hand off to Final Review

Mode B creates a new skill on disk. Before the skill is delivered to
the user as complete, it must pass `workflows/final-review.md`.

Invoke final-review with:
- The skill directory path.
- The complete Decisions Log from Phase 1.
- The tier classification from Phase 0.
- The Build Report from Phase 6.

If final-review returns:

- **DELIVERED**: the skill is complete. Report success to the user
  with file paths and the delivery report.
- **DELIVERED-WITH-DEFERRALS**: the skill is complete with agreed
  follow-ups. Report success and the deferral list.
- **BLOCKED**: re-enter the appropriate phase to address failed items:
  - Tier 1 TDD evidence failures → Phase 5 (Run tests)
  - Frontmatter, body, or structure failures → Phase 4 (Draft and
    write files), specifically the affected file
  - Decisions Log gaps → Phase 1 (Finalize remaining Quality Decisions)
  Then re-run final review.

Mode B creating is only complete when final-review marks the skill
DELIVERED or DELIVERED-WITH-DEFERRALS.

---

## Handoff

Creating's terminal handoff is to `workflows/final-review.md`. Final
review either delivers the skill back to the user or returns it for
further work.

If the skill exceeds expected size after build (SKILL.md over 500 lines
despite Pattern selection), recommend running `mode-c-splitting` (Phase 2
workflow) as a follow-up. This is a verbal recommendation, not an
automatic handoff.

---

## Constraints

- **No files written before GO.** All drafting happens in memory and is
  presented for GO before any disk write.
- **All 5 Quality Decisions must be in the Decisions Log** before
  writing.
- **Tier 1 must complete TDD loop before deployment gate passes.** A
  Tier 1 skill written without baseline RED scenarios is incomplete
  regardless of how good the body looks.
- **Read-back verification is mandatory.** A file is not written until
  the disk confirms it.

---

## Anti-patterns

- Starting to write files before all 5 Decisions are recorded.
- Writing files before presenting plan for GO.
- Skipping TDD for Tier 1 because "the skill is obvious."
- Treating the Decisions Log as a formality rather than a working
  document. The log captures reasoning that future maintainers need.
- Inflating Tier 3 with Tier 1 ritual. If the skill is a reference doc,
  do not write a rationalization table.
- Treating Phase 5 (tests) as optional because "we are out of time."
  Untested skills are not deployable.
- Skipping read-back verification because "I just wrote it." Read-back
  catches write failures, encoding issues, and partial writes.
- Allowing the Skeleton to mutate during creating without returning to
  outlining. If the structure needs to change, that is an outlining
  decision.

---

## Worked examples

For complete, filled-out examples of the artifacts this workflow
produces, see:

- `examples/decisions-log.md` — complete Decisions Log for a realistic
  scenario, useful when finalizing decisions in Phase 1.
- `examples/build-report.md` — complete Build Report from Phase 6,
  useful when assembling the final report.

Both examples follow the same scenario (`analyzing-postgres-queries`)
end-to-end, paired with `examples/intake-summary.md`.

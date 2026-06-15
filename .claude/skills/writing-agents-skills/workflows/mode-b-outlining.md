# Workflow: Mode B — Outlining (Scope to Skeleton)

## Purpose

Translates a Confirmed Scope into a structured skeleton: file structure,
section outline, and partial Quality Decisions. Produces a Skeleton that
the `creating` workflow can draft against.

This is the middle workflow in the natural chain
`exploring → outlining → creating`. It can also run standalone when
the user arrives with a clear scope but no structure in mind.

---

## Inputs

Either:

- A Confirmed Scope handoff from `exploring`.
- A user-provided scope description that contains: what the skill does,
  when to use it, what is in/out of scope, and an initial tier estimate.

If the input is missing any of these, route back to `exploring` or
ask the user to fill the gap. Outlining cannot operate on incomplete
scope.

---

## Outputs

- A **Skeleton**: proposed file structure, section outline per file, and
  estimated lengths.
- **Partial Decisions Log** filled in for: naming, progressive disclosure
  pattern, workflow architecture. (Degrees of freedom and description are
  finalized in `creating`.)
- A handoff package ready for the `creating` workflow.

---

## Phases

### Phase 0 — Verify workflow-specific inputs

Universal intake is already complete via the **Entry Workflow** in
SKILL.md, which loaded `references/collecting-context.md` and produced
the **Intake Summary**. Do not re-run the universal protocol.

If this workflow was invoked directly without Entry Workflow running
first, trigger the Entry Workflow before proceeding.

Build on the Intake Summary with these outlining-specific verifications:

- Verify the Confirmed Scope is complete (either inherited from
  `exploring` or provided directly by the user). If any required
  field is missing, surface the gap before proceeding.
- Re-run the existing skill scan with the now-narrowed scope — sometimes
  conflicts that did not appear in exploring surface here when the
  scope is specific.
- Check whether attached artifacts include examples to follow (other
  skills the user wants this one to resemble, reference documents to
  honor).

**Augment the Intake Summary** with: scope-completeness confirmation,
re-narrowed conflict scan results, and reference exemplars to honor.

### Phase 1 — Decide naming (Quality Decision 2)

Load `references/naming-conventions.md`.

From the working name in the Confirmed Scope, finalize:

- Confirm gerund form is appropriate, or document why a noun phrase fits
  better.
- Run the conflict check (`ls ~/.claude/skills/` plus grep).
- Verify length is reasonable (target 10-30 characters).
- Verify no reserved words.

Record the naming decision in the Decisions Log.

### Phase 2 — Decide progressive disclosure pattern (Quality Decision 4)

Load `references/progressive-disclosure.md`.

Based on the scope, pick the pattern:

- **Pattern 1 (inline):** if total content fits in <200 lines.
- **Pattern 2 (reference split):** if linear flow with heavy technical
  detail.
- **Pattern 3 (workflow split):** if two or more distinct execution
  paths.
- **Pattern 4 (domain split):** if one flow with branching by subject
  matter.

Record the chosen pattern with reasoning in the Decisions Log.

### Phase 3 — Decide workflow architecture (Quality Decision 5)

Load `references/workflows-architecture.md`.

If Pattern 3 was chosen, design the workflow set:

- List each workflow file with its purpose and approximate size.
- Define the workflow selector that will live in SKILL.md.
- Identify chaining relationships if any.
- Decide handoff style (light note vs structured artifact).

If Pattern 3 was not chosen, record "single workflow, inline" with
reasoning.

### Phase 4 — Draft the Skeleton

Compose the proposed file structure with section outlines:

```markdown
## Skeleton

### Directory structure
[tree showing all planned files]

### SKILL.md outline
- Section: [name] (~[N] lines) — [purpose]
- Section: [name] (~[N] lines) — [purpose]
- ...

### workflows/[file].md outline (if applicable)
- Phase: [name] — [purpose]
- ...

### references/[file].md outlines
- File: [name] (~[N] lines)
- TOC: [yes if >100 lines, no otherwise]
- Sections: [...]

### Total estimated lines: [N]
```

Estimate sizes realistically. Aim for SKILL.md under 500 lines after
build-out; references can be longer if needed.

### Phase 5 — Present plan for GO

Present:

- The Skeleton.
- The Partial Decisions Log (decisions 2, 4, 5).
- Notes on what `creating` workflow will need to finalize (decisions 1
  and 3, plus full body content).

Wait for explicit GO on the Skeleton. If the user wants changes, iterate
in this workflow before handoff.

### Phase 6 — Handoff to creating

Once GO is received on the Skeleton, package the handoff:

```markdown
## Outlining Handoff

Confirmed Scope: [verbatim from upstream]

Skeleton: [the agreed skeleton]

Partial Decisions Log:
  Decision 2 (Naming): [final name + reasoning]
  Decision 4 (Progressive Disclosure): [pattern + reasoning]
  Decision 5 (Workflow Architecture): [structure + reasoning]

Decisions for creating workflow to finalize:
  Decision 1 (Degrees of Freedom): [for each planned section]
  Decision 3 (Description): [draft to refine and verify]

Tier: [confirmed tier with TDD requirement reminder]
```

The user decides whether to chain immediately to `creating` or stop and
return later.

---

## Constraints

- **No file writes.** Outlining produces text outputs only.
- **No drafting.** Section outlines describe purpose, not content. The
  content comes in `creating`.
- **Cannot run without complete Confirmed Scope.** If scope is incomplete,
  route back to `exploring`.
- **Skeleton is binding.** Once GO is given on the skeleton, `creating`
  cannot restructure without returning to outlining.

---

## Anti-patterns

- Starting to write actual section content. That is creating's job.
- Producing a skeleton with vague placeholders ("section 1 — important
  stuff"). Each section needs a concrete purpose.
- Skipping pattern selection. The Skeleton has no integrity without a
  declared progressive disclosure pattern.
- Over-engineering the skeleton (deeply nested directories, many
  workflows for a small skill). Match structure to scope.
- Letting the skeleton drift larger than the scope warrants. If estimated
  total exceeds 2000 lines, the scope is too broad — return to
  exploring and split.
- Ignoring the user's referenced examples ("design this like skill X").
  Honor the reference unless it conflicts with rules.

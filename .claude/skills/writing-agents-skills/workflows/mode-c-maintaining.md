# Workflow: Mode C — Maintaining (Refactor / Update Existing Skill)

## Purpose

Updates or refactors an existing skill in response to evolving
requirements, real-world usage findings, or shifting conventions. Sits
between Mode A (specific FAIL repair, minimum change) and Mode B
(fresh creation) in scope. Mode C preserves the skill's identity and
most of its content while applying targeted change.

If the proposed change effectively rewrites the skill, route to Mode B
`creating` instead. If it is a specific FAIL from an audit report,
route to Mode A `fixing` instead.

---

## Inputs

- Target skill name and path (e.g., `~/.claude/skills/<name>/`).
- Reason for change. Common reasons:
  - New requirement (a use case the skill should now cover).
  - Learned-from-use finding (the skill behaves wrong under condition X).
  - Evolving conventions (the wider NORSAIN skill ecosystem now uses pattern Y).
  - Improvement opportunity (a section is unclear, redundant, or underspecified).
- Optional: a specific change description if the user has it pre-formulated.

If the target skill does not exist, the workflow cannot proceed — return to Entry Workflow for mode reclassification (likely Mode B).

---

## Outputs

- Modified skill on disk, with minimum surgical changes preserving everything that did not need to change.
- Updated Decisions Log — **appended, not overwritten**. Original decisions remain visible; revisions are timestamped additions.
- Build Report scoped to the changes (not a full rebuild report).
- Handoff to `workflows/final-review.md`.

---

## Phases

### Phase 0 — Verify workflow-specific inputs

Universal intake is already complete via the **Entry Workflow** in
SKILL.md, which loaded `references/collecting-context.md` and produced
the **Intake Summary**. Do not re-run the universal protocol.

If this workflow was invoked directly without Entry Workflow running
first, trigger the Entry Workflow before proceeding.

Build on the Intake Summary with these maintaining-specific
verifications:

- Confirm the target skill exists at the claimed path.
- Read the current `SKILL.md` and its frontmatter.
- Check for external-origin markers (`chainTo`, `validate`, `retrieval`,
  `pathPatterns`, `bashPatterns`). If present, the skill is off-limits;
  stop and inform the user.
- Read the existing Decisions Log if one is present (in build artifacts
  or as an asset).
- Confirm the proposed change is genuinely Mode C — not Mode A (specific
  FAIL) and not Mode B (effective rewrite).

**Augment the Intake Summary** with: target skill path, current
frontmatter snapshot, external-origin status, existence of prior
Decisions Log.

### Phase 1 — Analyze current state

Build an inventory of the skill as it stands today. This is the
baseline against which changes will be measured.

| Dimension | What to capture |
| --- | --- |
| File structure | All files with paths and line counts |
| Frontmatter | Current `name`, `description` (verbatim, with character count) |
| Tier classification | From original Decisions Log, or inferred from structure |
| Progressive disclosure pattern | Pattern 1 (inline), 2 (reference split), 3 (workflow split), or 4 (domain split) |
| Workflow architecture | If `workflows/` exists, the workflows present |
| Notable conventions | Any unusual choices made deliberately (e.g., "low freedom in section X because Y") |
| Existing evals | What scenarios are in `evals/evals.json` if present |
| Cross-references | Other skills that reference this one (scan SKILL.md files for the name) |

Cross-references matter: if another skill loads this one's references
by path, changing the path breaks the reference.

### Phase 2 — Define the change

State the change crisply. Use a before/after framing.

| Aspect | Before | After |
| --- | --- | --- |
| What section / file | [current state] | [proposed state] |
| Why | [problem with current state] | [how the change addresses it] |

For each of the 5 Quality Decisions, mark whether it needs revision:

| Decision | Revise? | Reason |
| --- | --- | --- |
| 1. Degrees of Freedom | yes / no | [if yes, what section, what level shift] |
| 2. Naming | yes / no | [yes only in renaming case — rare] |
| 3. Description | yes / no | [yes if scope or triggers have shifted] |
| 4. Progressive Disclosure | yes / no | [yes if pattern is shifting, e.g., inline → reference split] |
| 5. Workflow Architecture | yes / no | [yes if `workflows/` is being added or restructured] |

Most Mode C work revises 0-2 decisions. If the work revises 4+ decisions,
question whether this is really Mode C or actually Mode B (effective
rewrite — route accordingly).

If the change touches section order, section presence, or frontmatter
style, compare the proposed after-state against
`assets/skill-template.md`. Bring the skill closer to canonical form
when the change is already in that area; do not retrofit unrelated
sections (see retrofit policy in `assets/template-usage.md`).

### Phase 3 — Tier reassessment

Has the change affected the skill's risk profile?

| Scenario | Tier action |
| --- | --- |
| Adding content of similar risk to existing | Keep current tier |
| Adding governance / enforcement behavior | May upgrade Tier 2 → Tier 1 |
| Removing governance / enforcement behavior | May downgrade Tier 1 → Tier 2 |
| Adding reference material only | Keep current tier |
| Restructuring without behavior change | Keep current tier |

If tier changes, the TDD requirements for the changed sections change
accordingly (see `references/tdd-loop.md`). Document the reassessment.

### Phase 4 — Present plan for GO

Present the consolidated plan:

- Intake Summary (augmented in Phase 0).
- Current state analysis (Phase 1).
- Defined change with before/after (Phase 2).
- Decisions Log revisions (which decisions need updating, with new
  reasoning).
- Tier reassessment result (Phase 3).
- List of files to modify, add, or remove with expected line deltas.
- TDD plan for affected sections at the (possibly updated) tier.

Wait for explicit GO. Do not write to disk before GO.

### Phase 5 — Execute surgical changes

Once GO is received:

1. Apply changes with **minimum diff**. Preserve everything that does
   not need to change.
2. For each modified file, read it from disk after writing to verify
   the change took effect.
3. If a file is being removed entirely (rare), confirm it is not loaded
   by any other file in the skill before deleting.
4. If a file is being added, place it in the correct subdirectory and
   verify it loads from SKILL.md or another workflow.
5. **Append** to the Decisions Log:

   ```markdown
   ## Decisions Log update — [YYYY-MM-DD]

   ### Reason for change
   [...]

   ### Decisions revised
   [List of decisions revised with new reasoning. Old reasoning
   remains visible above this section.]

   ### Decisions preserved
   [Brief confirmation that other decisions still hold as previously
   recorded.]

   ### Tier change
   [if any, with reasoning]
   ```

Do not overwrite the original Decisions Log. Preserving the original
reasoning is part of the skill's history and aids future maintenance.

### Phase 6 — Run tier-graded TDD on affected sections

Scope: only the sections that changed, not the whole skill.

**Tier 1:**
- Re-run pressure scenarios for the affected section(s).
- Capture any new rationalizations.
- Update the rationalization table if new ones emerge.

**Tier 2:**
- Re-run scenario evals that touch the affected section(s).
- Confirm before/after comparison still shows improvement.
- If the change added a new behavior, add at least one new scenario eval.

**Tier 3:**
- Re-run retrieval/usage tests touching the changed area.

Document the scoped TDD outcome in the Build Report.

### Phase 7 — Hand off to Final Review

Mode C modifications affect a skill on disk. Final review is mandatory.

Invoke `workflows/final-review.md` with:
- The skill directory path.
- The updated Decisions Log (full history, with new revision appended).
- The current tier classification (possibly revised in Phase 3).
- The scoped Build Report from Phases 5-6.

If final-review returns:
- **DELIVERED**: the update is complete. Report success to the user with
  before/after summary.
- **DELIVERED-WITH-DEFERRALS**: the update is complete with agreed
  follow-ups.
- **BLOCKED**: re-enter the appropriate phase to address failed items.

Mode C is only complete when final-review marks the skill DELIVERED or
DELIVERED-WITH-DEFERRALS.

---

## Constraints

- **Minimum diff principle.** Mode C preserves everything that did not
  need to change. Aggressive cleanup of unrelated areas turns Mode C
  into Mode B.
- **Append to Decisions Log, never overwrite.** Original reasoning is
  history and aids future maintenance.
- **External-origin skills are off-limits.** Same rule as Mode A.
- **No files written before GO.** Phase 4 is the gate.
- **Scoped TDD only.** Do not re-run the entire eval suite — only the
  sections that changed.
- **If the work touches 4 or more of the 5 Quality Decisions, stop and
  question the mode.** That is likely Mode B in disguise.

---

## Handoff

Mode C's terminal handoff is to `workflows/final-review.md`. Final
review either delivers the updated skill back to the user or returns
it for further work.

If the maintenance work reveals that the skill's SKILL.md has grown
past 500 lines (or its structure no longer fits its progressive
disclosure pattern), recommend running `mode-c-splitting` (Phase 2
workflow) as a follow-up. This is a verbal recommendation in the
final report, not an automatic handoff.

---

## Anti-patterns

- Treating Mode C as Mode B and rewriting whole sections that did not
  need rewriting. Scope creep destroys the minimum-diff property.
- Treating Mode C as Mode A and only fixing surface symptoms when the
  user described a deeper structural concern. Under-scoping wastes
  the user's time.
- Overwriting the original Decisions Log instead of appending. The
  history is part of the skill's value.
- Touching multiple decisions because "while I'm here, I might as well
  also..." That is the Mode B path. Route accordingly.
- Skipping the cross-reference check in Phase 1 and breaking other
  skills that depend on this one.
- Running full skill-wide TDD when only one section changed. Wasted
  effort, dilutes signal.
- Modifying external-origin skills. The marker means the skill is
  third-party-maintained; changes belong upstream.
- Forgetting that Mode C still requires final-review. Modified skills
  must pass the same gate as new skills.

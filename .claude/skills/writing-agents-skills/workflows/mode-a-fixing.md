# Workflow: Mode A — Fixing (Post-Audit FAIL Repair)

## Purpose

Resolves specific FAILs identified in an audit report for an existing skill.
Applies the minimum change required to clear each FAIL, with no scope creep
into refactoring, restructuring, or general improvements.

This workflow assumes a concrete audit artifact exists. If there is no audit
report, the user is likely in Mode C (maintenance) instead — confirm during
Phase 0.

---

## Inputs

- An audit report listing FAIL entries with skill name, file, and rule
  violated.
- Read access to the skills in question.
- User authorization to modify them.

---

## Outputs

- One commit per skill modified, with each commit addressing only the FAILs
  in that skill (no unrelated edits).
- A short summary report listing what was fixed and what was skipped (and
  why).

---

## Phases

### Phase 0 — Verify workflow-specific inputs

Universal intake is already complete via the **Entry Workflow** in
SKILL.md, which loaded `references/collecting-context.md` and produced
the **Intake Summary**. Do not re-run the universal protocol.

If this workflow was invoked directly without Entry Workflow running
first (rare, but possible in test scenarios), trigger the Entry
Workflow before proceeding.

Build on the Intake Summary with these Mode A-specific verifications:

- Confirm the audit report exists and read it in full.
- For each skill named in the report, list the specific FAILs.
- Check each skill's frontmatter for external-origin markers (`chainTo`,
  `validate`, `retrieval`, `pathPatterns`, `bashPatterns`). Mark those
  skills as out of scope for modification.
- Confirm that the user wants Mode A (fix the FAILs) rather than Mode C
  (broader refactor that happens to include the FAILs).

**Augment the Intake Summary** with: the full FAIL list, the
out-of-scope list, and explicit mode confirmation.

### Phase 1 — Build the fix list

For each skill in scope, list each FAIL with:

- The exact text of the FAIL from the audit report.
- The file and line the FAIL refers to.
- The proposed minimum change to clear the FAIL.

Do not bundle FAILs from different skills into one fix. Each skill gets
its own fix list.

### Phase 2 — Present plan for GO

Present the consolidated plan:

- Skills in scope (with FAIL count per skill).
- Skills skipped (external-origin) and why.
- For each in-scope skill: the fix list with before/after for each item.
- Confirmation that no FAIL fix touches unrelated content.

Wait for explicit GO. Do not write to disk.

### Phase 3 — Execute

For each skill, in the order presented:

1. Read the current file.
2. Apply each fix from the fix list.
3. Re-read the file from disk to verify the change took effect.
4. Verify each FAIL the change addressed is now resolved (re-check against
   the audit rule text).
5. Move to next skill.

Apply fixes with minimum diff. If a FAIL fix tempts a broader change, note
it for a follow-up Mode C task but do not include it here.

Template conformance (`assets/skill-template.md`) is NOT a Mode A
driver. Retrofit only when the audit FAIL explicitly cites a
template-conformance rule (e.g., checklist item 3.11). General
divergence from the canonical scaffold is a Mode C concern, not Mode A.

### Phase 4 — Review

For each modified skill:

- Confirm directory name still matches frontmatter `name`.
- Confirm frontmatter is still valid (description under 1024 characters,
  name conforms to rules).
- Confirm SKILL.md body is still under 500 lines.
- Confirm no new violations introduced.
- Update evaluation tier classification if the FAIL fix changed the skill's
  criticality.

Produce a short report:
- Skills modified: count and names.
- FAILs cleared: count and IDs.
- Skills skipped (external-origin or other reason).
- Follow-up Mode C tasks noted but not done.

### Phase 5 — Hand off to Final Review

Mode A modifications affect skills on disk. Every modified skill must
pass `workflows/final-review.md` before the work is considered
complete.

For each modified skill:
- Invoke `final-review` with the skill path, the tier classification
  (carried over from the skill's existing classification), and a
  reference to the Phase 4 report.

If final-review returns BLOCKED on any modified skill, re-enter the
appropriate phase to address the failed items, then re-run final
review.

Mode A is only complete when every modified skill has been delivered
by final review.

---

## Handoff

Mode A's terminal handoff is to `workflows/final-review.md` (Phase 5
above). Final review either delivers the skill or returns it for
further work.

If the FAIL list reveals that a skill has deeper structural problems
beyond the specific FAILs, recommend a Mode C maintenance pass as a
follow-up. This is a verbal recommendation in the final report, not an
automatic handoff.

---

## Constraints

- **Minimum change only.** A FAIL about a typo gets a typo fix, not a
  rewrite of the surrounding paragraph.
- **No refactoring.** Even if the file structure is obviously suboptimal,
  do not improve it in this workflow.
- **External-origin skills are off limits.** Skip them and document the
  skip.
- **One commit per skill** if working in a git context, so each fix is
  independently revertable.

---

## Anti-patterns

- Bundling FAIL fixes for multiple skills into one commit. Breaks
  revertability.
- "Improving" the surrounding code while fixing a FAIL. Scope creep.
- Modifying an external-origin skill because "the FAIL is obvious." The
  origin rule exists for a reason.
- Skipping the read-back verification step. The fix is not done until
  the file on disk confirms it.
- Skipping the Intake Summary because "the audit report says everything
  I need." The summary documents what was understood, which protects
  against misreading the audit later.

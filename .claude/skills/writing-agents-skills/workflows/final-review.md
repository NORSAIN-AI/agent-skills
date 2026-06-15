# Workflow: Final Review (Cross-Mode)

## Purpose

Runs the comprehensive skill quality checklist as the last step before any skill is delivered as complete.
This is a **cross-mode workflow** — it is invoked at the end of Mode A (after fixes), Mode B `creating` (after build), and Mode C `maintaining` (after refactor).
It is not a mode of its own; it is the universal delivery gate.

Final review is **mandatory**. A skill that has not passed final review is not delivered, regardless of how complete it looks.
The workflow either marks the skill DELIVERED or returns it to the appropriate workflow with a list of items to fix.

---

## Inputs

- The skill being reviewed: its directory path on disk.
- The Decisions Log from the originating workflow (for cross-checking items in checklist sections 9 and 10).
- The tier classification (drives which sections of the checklist apply).
- The originating workflow's build report (if any).

If any input is missing — particularly the tier classification or Decisions Log — surface the gap before proceeding.
Final review cannot operate on undocumented work.

---

## Outputs

- A **Delivery Report** with PASS / FAIL / N/A for every applicable checklist item.
- A **delivery status**: DELIVERED, DELIVERED-WITH-DEFERRALS, or BLOCKED.
- If BLOCKED: a list of items that must be addressed and the workflow to return to.
- If DELIVERED: confirmation back to the user with file paths, tier, and any deferred items.

---

## Phases

### Phase 0 — Verify workflow-specific inputs

Final review is always invoked by another workflow (Mode A `fixing`,
Mode B `creating`, Mode C `maintaining`). At this point, the Entry
Workflow's intake has already produced an Intake Summary and the
calling workflow has produced its own outputs. Do not re-run the
universal intake protocol.

Verify the final-review-specific inputs are present:

- Confirm the skill directory exists at the claimed path.
- Confirm SKILL.md is readable.
- Confirm the Decisions Log is accessible (from the calling workflow's
  output or saved as an artifact).
- Confirm the tier classification is recorded.

If any of these fail, do not proceed. Return to the calling workflow
with a clear request for the missing input.

**Produce:** a short readiness confirmation. Do not produce a new
Intake Summary — the universal one from Entry Workflow remains the
canonical record.

### Phase 1 — Load the checklist

Load `assets/skill-quality-checklist.md`. Note the 12 categories and the
tier-conditional items.

Based on the skill's tier and structure:

- Mark categories that apply (e.g., skip Section 5 Workflow files if
  the skill has no `workflows/` directory).
- Mark tier-conditional items as REQUIRED or N/A based on the tier.

### Phase 2 — Walk the checklist

For each applicable item, in order:

1. Read the relevant file(s) or run the relevant command.
2. Evaluate against the item's criterion.
3. Record one of:
   - **PASS** with evidence: a quoted line, command output, line count,
     or specific observation.
   - **FAIL** with reason: what is wrong and where.
   - **N/A** with reason: why this item does not apply to this skill.

Do not batch this. Walk one item at a time, record one result at a time.
Batching causes items to be glossed over.

**Useful commands during this phase:**

```bash
# Frontmatter validation
head -20 <skill>/SKILL.md

# Body length
wc -l <skill>/SKILL.md

# Description character count
awk '/^description:/,/^---$/' <skill>/SKILL.md | sed '1d;$d' | tr -d '\n' | wc -c

# Reference depth check
find <skill>/references/ -name "*.md" -exec grep -l "references/" {} \;

# Workflow chaining check
find <skill>/workflows/ -name "*.md" -exec grep -l "workflows/" {} \;

# Dead file detection (in references/)
for f in <skill>/references/*.md; do
  name=$(basename "$f")
  grep -r "$name" <skill>/SKILL.md <skill>/workflows/ 2>/dev/null | head -1 || echo "DEAD: $f"
done
```

### Phase 3 — Tier-specific gate evaluation

After all items are walked:

- For **Tier 1**: check whether all deployment gate items (10.1-10.5)
  passed. If any failed, the skill is automatically BLOCKED regardless
  of other passes.
- For **Tier 2**: check whether quality bar items (10.6-10.8) passed.
  Failures result in DELIVERED-WITH-DEFERRALS, with the user's
  agreement to address them in a follow-up.
- For **Tier 3**: check quality bar items (10.9-10.11). Failures
  result in DELIVERED-WITH-DEFERRALS or BLOCKED depending on user
  decision.

### Phase 4 — Decide delivery status

Apply the BLOCKED vs DEFERRED ALLOWED rules from the checklist:

**BLOCKED** if any of these failed:
- Tier 1 deployment gate items (10.1-10.5)
- Frontmatter validation (1.1-1.13)
- Naming and placement (2.1-2.2)
- Body structure spec violations (3.1, 3.2)
- External-origin violations (11.1)
- Broken internal links (12.1-12.2)

**DELIVERED-WITH-DEFERRALS** if:
- Some Tier 2 or Tier 3 quality items failed, AND
- The user agrees to address them in a follow-up, AND
- No BLOCKED items above.

**DELIVERED** if:
- All required items passed, OR
- Only N/A items in non-applicable categories.

### Phase 5 — Present Delivery Report

Compose the report using the template from the checklist:

```markdown
## Delivery Report: [skill name]

Date: [YYYY-MM-DD]
Tier: [1 / 2 / 3]
Surface(s): [...]

### Summary
- Items checked: [N]
- Passed: [N]
- Failed: [N]
- N/A: [N]

### Failed items
| ID | Item | Reason | Remediation |
| --- | --- | --- | --- |
| [X.Y] | [text] | [why it failed] | [what to do] |

### Tier-specific gate
[result]

### Delivery status
[DELIVERED / DELIVERED-WITH-DEFERRALS / BLOCKED]

### Next action
[For DELIVERED: list of files and confirmation]
[For DELIVERED-WITH-DEFERRALS: list of follow-ups agreed with user]
[For BLOCKED: return to workflow X to address items Y, Z]
```

Present the report to the user.

### Phase 6 — Handoff back to originating workflow

**If DELIVERED or DELIVERED-WITH-DEFERRALS:**

Return control to the user with the skill marked complete. The
originating workflow's build report is now closed.

**If BLOCKED:**

Hand off to the appropriate workflow with the specific items to
address:

- Frontmatter, body, naming failures → return to `mode-c-maintaining`
  (Phase 2) or `mode-b-creating` (if still in creation context).
- TDD evidence failures (Tier 1) → return to `mode-b-creating` Phase 5
  (Run Tests).
- External-origin violations → return to `mode-a-fixing` Phase 0 (the
  affected skill should not have been touched).
- Broken links or dead files → return to the relevant workflow's draft
  phase.

The handoff includes:
- The list of failed items with reasons.
- The specific phase to re-enter.
- An instruction to re-run final review after fixes.

---

## Constraints

- **Walk one item at a time.** Batching items causes them to be
  glossed over.
- **Require concrete evidence for PASS.** Do not give the benefit of
  the doubt. "Looks fine" is not evidence.
- **Do not auto-defer.** Ask the user before deferring any quality bar
  item.
- **Tier 1 gate is hard.** No exceptions, no "we'll fix it later."
  Tier 1 skills with incomplete deployment gates are not delivered.
- **No file writes in this workflow.** Final review is read-only on
  the skill being reviewed. Fixes happen in other workflows.

---

## Handoff

Final review either:

- **Delivers the skill** back to the user (closes the work), or
- **Hands off to a fix workflow** with specific items to address, then
  expects to be re-invoked.

There is no further handoff downstream from final review when delivery
succeeds.

---

## Anti-patterns

- Skipping items because "the rest passed, this one is probably fine
  too." Each item must be evaluated independently.
- Marking PASS without evidence. The evidence is the proof; without
  it, the PASS is a guess.
- Treating BLOCKED items as warnings to be acknowledged rather than
  failures to be fixed. BLOCKED means BLOCKED.
- Auto-deferring without user agreement. The user owns the deferral
  decision.
- Running final review on incomplete work — for example, before all
  planned files are written. Final review is the last step, not a
  spot-check during build.
- Modifying the skill during final review. Final review observes; it
  does not edit. Any change requires returning to a workflow that
  writes.
- Skipping final review because "the skill is small and obviously
  correct." Final review is universal — no skill is exempt.

---

## Worked examples

For complete Delivery Reports — one DELIVERED case and one BLOCKED case
— see `examples/delivery-report.md`. Load it when assembling the report
in Phase 5, especially if a BLOCKED outcome is likely and the
remediation structure is non-obvious.

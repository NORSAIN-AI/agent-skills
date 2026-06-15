# Skill Quality Checklist — Complete Pre-Delivery Review

The comprehensive checklist that EVERY skill must pass before being
delivered as complete. Loaded and executed by `workflows/final-review.md`.

This is not a passive reference. The final-review workflow walks through
every item, records PASS or FAIL with evidence, and refuses to mark the
skill as delivered until all required items pass.

---

## How to use this checklist

The final-review workflow:

1. Loads this file.
2. Walks through each category in order.
3. For each item, records:
   - **PASS** with evidence (quoted text, command output, line count)
   - **FAIL** with the specific reason and remediation step
   - **N/A** if the item does not apply (e.g., scripts items for a skill
     with no scripts)
4. At the end, produces a delivery report.
5. Blocks delivery if any required item failed.

Items marked **(Tier 1 only)**, **(Tier 2 only)**, or **(if applicable)**
are conditionally required.

---

## Categories

1. Frontmatter and metadata
2. Naming and placement
3. SKILL.md body structure
4. Reference files
5. Workflow files (if applicable)
6. Assets (if applicable)
7. Scripts (if applicable)
8. Evaluations and TDD evidence
9. Five Quality Decisions documentation
10. Tier-specific requirements
11. External-origin compliance
12. Cross-references and links

---

## 1. Frontmatter and metadata

- [ ] **1.1** `name` field present and non-empty.
- [ ] **1.2** `name` is 1-64 characters.
- [ ] **1.3** `name` contains only lowercase letters, digits, hyphens.
- [ ] **1.4** `name` does not start or end with a hyphen.
- [ ] **1.5** `name` contains no consecutive hyphens.
- [ ] **1.6** `name` contains no reserved words (`anthropic`, `claude`).
- [ ] **1.7** `description` field present and non-empty.
- [ ] **1.8** `description` is 1024 characters or fewer.
- [ ] **1.9** `description` contains no `<` or `>` characters.
- [ ] **1.10** `description` is written in third person, imperative voice.
- [ ] **1.11** `description` states both what the skill does AND when to use it.
- [ ] **1.12** `description` does NOT summarize the skill's internal workflow
        (no "first... then... finally..." sequence).
- [ ] **1.13** No frontmatter fields beyond `name` and `description` for
        standard NORSAIN skills (unless Claude Code-specific fields are
        intentionally used).

## 2. Naming and placement

- [ ] **2.1** Directory name matches the `name` field exactly (case-sensitive).
- [ ] **2.2** Skill placed under correct root (`~/.claude/skills/` for
        global, `<repo>/.claude/skills/` for repo-local).
- [ ] **2.3** Name follows NORSAIN gerund-form preference, or noun-phrase
        deviation is documented in the Decisions Log.
- [ ] **2.4** Name length is reasonable (target 10-30 characters; longer
        names justified by scope).
- [ ] **2.5** Conflict scan completed — no exact name match, no significant
        scope overlap with existing skills.

## 3. SKILL.md body structure

- [ ] **3.1** SKILL.md exists at the skill root.
- [ ] **3.2** SKILL.md body is under 500 lines (excluding frontmatter).
- [ ] **3.3** SKILL.md contains an Overview section.
- [ ] **3.4** SKILL.md contains a Quick Start or equivalent entry-point
        section.
- [ ] **3.5** SKILL.md contains a References section (if any references are
        bundled).
- [ ] **3.6** SKILL.md contains an Anti-patterns section (or equivalent
        "what not to do" guidance).
- [ ] **3.7** Terminology is consistent throughout (one term per concept;
        no mixed synonyms).
- [ ] **3.8** No time-sensitive statements in main guidance (no dates, no
        "before/after version X" outside an explicit Old Patterns section).
- [ ] **3.9** Content is concise — does not explain things the agent
        already knows (PDF format, what HTTP is, etc.).
- [ ] **3.10** Multi-step operations use checklists with `- [ ]` syntax.
- [ ] **3.11** SKILL.md follows the canonical scaffold in
        `assets/skill-template.md`: REQUIRED sections present, section
        order preserved, canonical frontmatter style used. Any
        deviation has a matching Decisions Log entry per
        `assets/template-usage.md`. (N/A for skills authored before
        the template was introduced.)

## 4. Reference files

(N/A if the skill has no references/ directory)

- [ ] **4.1** All reference files are exactly one level deep from SKILL.md.
- [ ] **4.2** No transitive reference chains (`SKILL.md → a.md → b.md`).
- [ ] **4.3** Reference filenames are descriptive (no `doc1.md`, `notes.md`).
- [ ] **4.4** All paths use forward slashes only (no Windows backslashes).
- [ ] **4.5** Reference files over 100 lines include a table of contents
        at the top.
- [ ] **4.6** Every reference file in `references/` is actually loaded by
        SKILL.md or a workflow (no dead files).
- [ ] **4.7** SKILL.md's References section documents when each reference
        is loaded.

## 5. Workflow files (if applicable)

(N/A if the skill has no workflows/ directory)

- [ ] **5.1** Each workflow file follows the standard shape (Purpose,
        Inputs, Outputs, Phases, Handoff, Anti-patterns).
- [ ] **5.2** SKILL.md contains a workflow selector (table or decision
        tree) that routes to each workflow.
- [ ] **5.3** Every workflow file is referenced from SKILL.md (no orphan
        workflows).
- [ ] **5.4** Workflow files load reference files via correct relative
        paths.
- [ ] **5.5** Workflow files do not load other workflow files (no
        transitive workflow chaining via filesystem).
- [ ] **5.6** Workflow naming follows the `mode-X-Y.md` convention or
        equivalent that maps clearly to user signals.
- [ ] **5.7** If chaining is described, the handoff schemas between
        chained workflows are aligned (upstream output matches downstream
        input).

## 6. Assets (if applicable)

(N/A if the skill has no assets/ directory)

- [ ] **6.1** Assets are organized by type (`assets/checklists/`,
        `assets/templates/`, etc.).
- [ ] **6.2** Every asset is referenced from SKILL.md or a workflow (no
        dead assets).
- [ ] **6.3** Template files use clear placeholders (ALL_CAPS or
        `[brackets]`) that cannot be confused with real content.

## 7. Scripts (if applicable)

(N/A if the skill has no scripts/ directory)

- [ ] **7.1** Every script handles errors explicitly with actionable
        messages.
- [ ] **7.2** No "voodoo constants" — all magic numbers are documented
        with reasoning.
- [ ] **7.3** Required packages are listed in SKILL.md and verified
        available in the target environment.
- [ ] **7.4** Script file paths use forward slashes only.
- [ ] **7.5** Execution intent is explicit in instructions ("Run X to..."
        vs "See X for the algorithm").
- [ ] **7.6** If MCP tools are referenced, fully-qualified names follow
        `ServerName:tool_name` format.
- [ ] **7.7** Scripts are tested at least once with representative input.

## 8. Evaluations and TDD evidence

- [ ] **8.1** Tier classification is recorded in the Decisions Log.
- [ ] **8.2** If Tier 1 or 2: `evals/evals.json` exists and contains at
        least 3 scenarios.
- [ ] **8.3** If Tier 1 or 2: evals cover real usage gaps, not only happy
        paths.
- [ ] **8.4** If Tier 1: baseline (RED) scenarios were run and
        rationalizations captured.
- [ ] **8.5** If Tier 1: skill body contains a rationalization table
        populated with at least the baseline rationalizations.
- [ ] **8.6** If Tier 1: skill body contains a Red Flags list.
- [ ] **8.7** If Tier 1: GREEN re-run with the skill shows the agent now
        complies.
- [ ] **8.8** If Tier 1: REFACTOR cycles have plateaued (no new
        rationalizations emerging in the last round).
- [ ] **8.9** If Tier 2: before/after comparison showed measurable
        improvement.
- [ ] **8.10** If Tier 2: at least one refinement loop completed.
- [ ] **8.11** If Tier 3: retrieval test (2-3 prompts) passed.
- [ ] **8.12** If Tier 3: usage test (1-2 prompts) passed.

## 9. Five Quality Decisions documentation

- [ ] **9.1** Decisions Log exists (either as part of the build report or
        as an asset in the skill).
- [ ] **9.2** Decision 1 (Degrees of Freedom) recorded with level and
        reasoning per major section.
- [ ] **9.3** Decision 2 (Naming) recorded with final name, form,
        conflict scan result, alternatives considered.
- [ ] **9.4** Decision 3 (Description) recorded with final text, character
        count, what+when breakdown, pushy signals list, workflow-summary
        check.
- [ ] **9.5** Decision 4 (Progressive Disclosure) recorded with chosen
        pattern and reasoning.
- [ ] **9.6** Decision 5 (Workflow Architecture) recorded with structure
        choice and reasoning.

## 10. Tier-specific requirements

**Tier 1 deployment gate (all must pass):**

- [ ] **10.1** RED-GREEN-REFACTOR cycle completed and documented.
- [ ] **10.2** Rationalization table populated.
- [ ] **10.3** Red flags list present.
- [ ] **10.4** Pressure scenarios documented (minimum 2-3 with combined
        pressure types).
- [ ] **10.5** Spirit-vs-letter principle stated in the skill body.

**Tier 2 quality bar:**

- [ ] **10.6** Minimum 3 scenario evals present.
- [ ] **10.7** Before/after comparison documented.
- [ ] **10.8** One refinement loop completed.

**Tier 3 quality bar:**

- [ ] **10.9** Retrieval test scenarios documented.
- [ ] **10.10** Usage test scenarios documented.
- [ ] **10.11** User quality review completed.

## 11. External-origin compliance

- [ ] **11.1** No external-origin skills were modified (skills with
        `chainTo`, `validate`, `retrieval`, `pathPatterns`, or
        `bashPatterns` in their frontmatter).
- [ ] **11.2** This skill itself does not introduce external-origin
        markers unless it is genuinely third-party-maintained.

## 12. Cross-references and links

- [ ] **12.1** All internal links between files use correct relative
        paths.
- [ ] **12.2** All referenced files exist at the paths claimed.
- [ ] **12.3** No broken links to external URLs (those that can be
        verified — for those that cannot, note them as unverified).
- [ ] **12.4** If the skill references other skills, the references use
        skill names (not file paths) and indicate whether they are
        REQUIRED or OPTIONAL.

---

## Delivery report template

The final-review workflow produces this report at the end:

```markdown
## Delivery Report: [skill name]

Date: [YYYY-MM-DD]
Tier: [1 / 2 / 3]
Surface(s): [Claude Code / Claude.ai / Cowork / all]

### Summary
- Items checked: [N]
- Passed: [N]
- Failed: [N]
- N/A: [N]

### Failed items (if any)
| ID | Item | Reason | Remediation |
| --- | --- | --- | --- |
| [X.Y] | [text] | [why it failed] | [what to do] |

### Tier-specific gate
[Tier 1: blocked / passed] [Tier 2: recommended pass / pass] [Tier 3: pass]

### Delivery status
[DELIVERED / BLOCKED — return to workflow X to address items Y]
```

---

## When a failure means BLOCKED vs DEFERRED

- **BLOCKED** (must fix before delivery):
  - Any Tier 1 deployment gate item (10.1-10.5).
  - Any frontmatter validation failure (1.1-1.13).
  - Naming/placement failures (2.1-2.2).
  - Body structure failures that violate the spec (3.1, 3.2).
  - External-origin violations (11.1).
  - Broken internal links (12.1-12.2).

- **DEFERRED ALLOWED** (can be noted as follow-up):
  - Tier 2 refinement loops if eval skeleton is in place.
  - Tier 3 user review if the user explicitly defers it.
  - Minor consistency issues (3.7, 3.8) that the user signs off on
    knowing they exist.

The workflow asks the user before deferring anything — it does not
auto-defer.

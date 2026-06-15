# Collecting Context — The Intake Protocol

The intake protocol that every workflow runs in **Phase 0** before any design or implementation work begins.
Reference loaded by all `workflows/mode-*.md` files.

The single most common failure mode in skill creation is jumping to drafting on insufficient input. This protocol forces a deliberate intake step.

---

## Contents

- Why intake matters
- Step 1: Context inventory
- Step 2: Input volume assessment
- Step 3: File parsing protocol
- Step 4: Existing skill scan
- Step 5: Gap analysis
- Step 6: Batched clarification
- Step 7: Mode and workflow confirmation
- Output: Intake Summary

---

## Why intake matters

When a skill is invoked with the prompt *"build a skill for X"*, the input may
vary from a single sentence to a directory of artifacts. Without a structured
intake, the agent either:

- Asks too many narrow questions, exhausting the user.
- Drafts confidently on assumptions that turn out wrong.
- Misses obvious context already present in attached files or recent messages.

The intake protocol resolves this by inventorying what is present, identifying
what is missing, and asking only what cannot be derived.

---

## Step 1: Context inventory

Enumerate every available context source. Do not assume; verify.

| Source | What to check |
| --- | --- |
| Explicit user prompt | The verbatim request — exact wording, qualifiers, constraints |
| Attached files | Count, type, size — read each one, never infer from filename |
| URLs in the prompt | Fetch and read each unless explicitly told not to |
| Conversation history | Earlier messages in this session, including corrections and preferences |
| User memories | Long-term context about the user, their projects, conventions |
| Linked references | Cross-references to other skills, repos, or documents |
| Repository context | If working inside a repo, scan README, CLAUDE.md, recent commits |

Write the inventory as a short list. This becomes the first part of the Intake
Summary output.

---

## Step 2: Input volume assessment

Classify the input by density to choose the right intake style.

| Class | Signal | Intake response |
| --- | --- | --- |
| **Thin** | Single sentence, no files, no examples | Heavy discovery questioning. Ask for one real example before architecture. |
| **Medium** | Paragraph plus 1-2 files, or detailed conversation | Targeted clarification of 2-4 unknowns |
| **Heavy** | Multiple files, detailed brief, or rich session history | Parse everything, then validate understanding with a summary |

The class determines the cost of asking versus the risk of assuming.

---

## Step 3: File parsing protocol

For every attached file:

1. Read the file. Do not infer content from the filename or extension alone.
2. For large bundles (more than five files), produce a one-line summary per
   file before continuing.
3. If the file is a code file or configuration, note the language, structure,
   and any obvious conventions in use.
4. If the file is documentation, note the format (markdown, plain text, table)
   and the apparent scope.
5. If the file appears to BE a skill (has `SKILL.md` or similar structure),
   treat it as the highest-priority context source — this signals a reference
   or template the user wants honored.

Never skip this step on the assumption that filenames are self-explanatory.
A file named `example.md` may be canonical reference, scratch notes, or
unrelated context that was attached by accident.

---

## Step 4: Existing skill scan

Before designing anything new, scan the current skill ecosystem for:

- **Naming conflicts** — proposed name matches or closely resembles an existing
  skill name.
- **Overlap** — proposed scope overlaps materially with an existing skill.
- **Cross-references** — existing skills that would need to be updated if the
  new skill is built.

In `~/.claude/skills/`:

```bash
ls ~/.claude/skills/
grep -r "^name:" ~/.claude/skills/*/SKILL.md
```

Scan results go into the Intake Summary. If overlap is significant, the
recommended workflow may shift from `creating` to `maintaining` (extend
existing skill) or `splitting` (carve out subset).

---

## Step 5: Gap analysis

For every required dimension of a skill, mark whether the information is
present, partially present, or missing:

| Dimension | Required for | Notes |
| --- | --- | --- |
| Trigger conditions | All skills | When does this skill activate? |
| Scope (in / out) | All skills | What is explicitly NOT covered? |
| Tier classification | All skills | 1, 2, or 3 — determines TDD rigor |
| Surface target | All skills | Claude Code, Claude.ai, Cowork, or all |
| Output expectations | Most skills | What does success look like? |
| Existing artifacts | Heavy-input cases | Files, examples, code to extract from |
| Constraints | All skills | Token budget, performance, dependencies |

Mark each as `present`, `partial`, or `missing`. Only the `missing` and
`partial` items become candidate clarification questions in Step 6.

---

## Step 6: Batched clarification

Ask only what cannot be derived. Batch the questions.

**Rules:**

- Maximum four questions per round. Never spam.
- Use `ask_user_input_v0` with discrete options where the answer space is
  enumerable. Free-text only when the question is genuinely open.
- If input is too thin, the first question should be **"Show me one real
  example"** — not architectural questions. Architecture follows examples,
  not the other way around.
- If multiple workflows are plausible, the first question should be **"which
  workflow"** — confirming mode and workflow before asking design questions.

**Anti-pattern: serial questioning.** Asking one question, getting an answer,
asking the next, etc. This burns user attention. Batch always.

---

## Step 7: Mode and workflow confirmation

After intake, confirm:

1. **Mode** — A (fix audit), B (create new), or C (maintain existing).
2. **Workflow** — within Mode B specifically, which approach matches the input
   maturity: `exploring`, `outlining`, `creating`, or `extracting`.

The phrase *"create a skill for X"* often means something other than `creating`
workflow specifically:

| User says | Often actually means | Correct workflow |
| --- | --- | --- |
| "Create a skill for X" with vague X | Wants to explore if X should be a skill | `mode-b-exploring` |
| "Create a skill from this session" | Has artifacts, needs extraction | `mode-b-extracting` (Phase 2) |
| "Fix the skill for X" | Refers to known FAILs from audit | `mode-a-fixing` |
| "Update the skill for X" | Wants behavior change in existing skill | `mode-c-maintaining` (Phase 2) |

Confirm mode and workflow explicitly. Never proceed on assumption.

---

## Output: Intake Summary

Every workflow's Phase 0 produces an Intake Summary with these sections:

```markdown
## Intake Summary

### Context inventory
- [list of context sources used]

### Input volume class
[thin | medium | heavy]

### Files parsed
- [filename]: [one-line summary]

### Existing skill scan
- Naming conflicts: [list or "none"]
- Overlap: [list or "none"]

### Gap analysis
| Dimension | Status | Notes |
| --- | --- | --- |
| [...] | present/partial/missing | [...] |

### Clarifications requested
[summary of questions asked and answers received, or "none required"]

### Confirmed mode and workflow
Mode: [A | B | C]
Workflow: [name]

### Recommended next phase
[description of what happens next]
```

This summary is the first section of the plan presented for GO. The user
sees exactly what was understood before any design decisions were made.

---

## Anti-patterns

- Do not skip intake when input "seems clear" — clarity is often illusory.
- Do not infer file contents from filenames.
- Do not ask the user to fill gaps that could be filled by reading attached
  files first.
- Do not ask one question at a time across multiple turns.
- Do not proceed past Phase 0 without producing an Intake Summary.
- Do not assume the user wants the `creating` workflow just because they
  said "create a skill" — they may want `exploring` or `extracting`.

---

## Worked example

For a complete, realistic Intake Summary populated across all seven
sections — using the `analyzing-postgres-queries` scenario as the
illustrative case — see `examples/intake-summary.md`. Load it when
running the intake protocol for the first time, or when the produced
Intake Summary feels thin and a fuller reference helps calibrate.

# Naming Conventions

The rules every new skill name must follow. The second of five quality decisions every new skill must make explicitly.

A skill name is the first thing the agent matches against a user request, and the only thing that appears in error messages, slash commands,
and documentation cross-references. Inconsistent or vague names degrade the entire skill ecosystem.

---

## Contents

- The hard rules
- Gerund-form preference
- Length and character constraints
- Reserved words
- Conflict checking
- Directory name match
- Examples
- Anti-patterns

---

## The hard rules

These come from the Agent Skills specification and are non-negotiable.

| Rule | Value |
| --- | --- |
| Character set | Lowercase letters `a-z`, digits `0-9`, hyphens `-` only |
| Length | 1 to 64 characters |
| First and last character | Must not be a hyphen |
| Consecutive hyphens | Not allowed (`pdf--processing` is invalid) |
| Reserved words | `anthropic`, `claude` (must not appear anywhere in the name) |
| Directory name | Must match the `name` field in frontmatter exactly |

A skill that violates any of these will fail validation and will not load.

---

## Gerund-form preference

NORSAIN convention: prefer gerund form (verb + `-ing`) for skill names. The
gerund describes the activity the skill enables, which matches the natural
way users phrase intent.

**Preferred (gerund):**
- `writing-agents-skills`
- `auditing-langgraph-mas`
- `evaluating-competitions`
- `creating-slash-commands`
- `developing-skills`

**Acceptable (noun phrase):**
- `pdf-processing`
- `code-review`
- `data-analysis`

**Acceptable (imperative verb):**
- `process-pdfs`
- `review-code`

**Discouraged (abstract noun):**
- `helper`, `utils`, `tools` — vague, do not communicate scope
- `documents`, `data`, `files` — generic, do not communicate intent

The gerund form wins because it answers the user's natural question: *"what
does this skill help me do?"* The answer matches the name directly.

---

## Length and character constraints

The 64-character limit is generous. Aim for considerably shorter — most
useful skill names are between 10 and 30 characters. Long names are harder
to type, harder to remember, and clutter documentation.

**Too long:**
- `comprehensive-mas-architecture-design-and-validation-skill`

**Right size:**
- `auditing-mas-architecture`

If you cannot describe the skill in a short name, the skill's scope is
probably too broad. Split it.

---

## Reserved words

The names `anthropic` and `claude` are reserved by the specification and may
not appear anywhere in a skill name.

**Invalid:**
- `claude-helper`
- `anthropic-mcp-wrapper`
- `my-claude-skills`

**Valid alternatives:**
- `agent-helper`
- `mcp-wrapper`
- `personal-skills`

---

## Conflict checking

Before finalizing a name, scan the existing skill ecosystem:

```bash
ls ~/.claude/skills/ | grep -i "<proposed-keyword>"
grep -ri "^name:" ~/.claude/skills/*/SKILL.md
```

Check for:

1. **Exact match** — another skill with the same name. Cannot proceed; pick
   a different name.
2. **Substring match** — another skill whose name contains or is contained
   by the proposed name. May cause user confusion; consider renaming.
3. **Semantic overlap** — another skill with a similar name and similar
   scope. The decision may be to extend the existing skill rather than
   create a new one (route to `mode-c-maintaining`).

The conflict check is required for Mode B. Skip it and you risk shipping
a skill that is functionally a duplicate.

---

## Directory name match

The directory containing `SKILL.md` must be named identically to the
`name` field in the frontmatter.

**Correct:**
```text
~/.claude/skills/writing-agents-skills/SKILL.md
```
with `name: writing-agents-skills` in frontmatter.

**Incorrect (mismatch):**
```text
~/.claude/skills/WritingSkills/SKILL.md
```
with `name: writing-agents-skills` in frontmatter — the directory uses different
casing.

A mismatch will fail validation and will not load.

---

## Examples

| Name | Verdict | Reasoning |
| --- | --- | --- |
| `writing-agents-skills` | Good | Gerund, clear scope, no reserved words |
| `pdf-processing` | Good | Acceptable noun phrase, clear |
| `helper` | Bad | Too vague |
| `claude-helper` | Bad | Reserved word |
| `PDF-Processing` | Bad | Uppercase not allowed |
| `pdf--processing` | Bad | Consecutive hyphens |
| `-pdf` | Bad | Starts with hyphen |
| `pdf-` | Bad | Ends with hyphen |
| `comprehensive-pdf-text-extraction-tool` | Bad | Too long, scope too broad |
| `extracting-pdf-text` | Good | Gerund, focused scope |

---

## How to make this decision explicitly

In every Mode B workflow, when filling out the 5 Quality Decisions log,
record:

```markdown
### Decision 2: Naming

Proposed name: [name]
Form: [gerund | noun phrase | imperative]
Length: [N characters]
Conflict check: [date scanned, list of similar existing skills found]
Directory: [confirmed match with name field]
Reasoning: [why this name over alternatives considered]
```

State the alternatives that were considered. This prevents revisiting the
naming decision repeatedly in later maintenance.

---

## Anti-patterns

- Picking a name without scanning for conflicts first.
- Using vague catch-all names (`helper`, `utils`, `tools`).
- Using reserved words (`claude`, `anthropic`) anywhere in the name.
- Mismatching the directory name and the frontmatter `name` field.
- Using uppercase, underscores, or special characters.
- Names so long they signal the skill's scope is too broad.
- Cute or domain-internal names that the agent cannot match against
  natural user intent (`thor`, `project-zeta`, `op-thunder`).

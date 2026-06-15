# Writing Effective Descriptions

The `description` field is the single most important triggering mechanism in a skill.

A skill with an unclear description will not activate when it should, even if its body is excellent.
A skill with an overly broad description will trigger inappropriately, polluting context for unrelated tasks.

---

## Contents

- Why the description matters
- The NORSAIN policy: what + when
- Third-person, imperative voice
- Pushy descriptions
- The workflow-summary anti-pattern
- Length and constraints
- Good and bad examples
- How to verify trigger accuracy
- How to make this decision explicitly
- Anti-patterns

---

## Why the description matters

The agent loads only the `name` and `description` of every available skill
at session start. When a user prompt arrives, the agent decides which
skill bodies to read based on whether the description matches the intent.

This means the description carries the entire burden of activation. The
SKILL.md body could be perfect — if the description does not match the
prompt, the body will never be read.

A description has two jobs:

1. **Communicate scope** — what the skill does, in plain language.
2. **Communicate triggers** — when the skill should activate, with enough
   keyword density to match natural user phrasing.

Both jobs must be done in fewer than 1024 characters.

---

## The NORSAIN policy: what + when

NORSAIN skills follow the Anthropic convention: the description must state
**both what the skill does and when to use it**, in that order, in one or
two sentences.

**Pattern:**

```yaml
description: >
  [What the skill does, in third person, with key nouns and verbs.]
  Use when [specific trigger conditions, contexts, and signal phrases].
```

**Example (Anthropic Excel skill):**

```yaml
description: >
  Analyze Excel spreadsheets, create pivot tables, generate charts. Use
  when analyzing Excel files, spreadsheets, tabular data, or .xlsx files.
```

The first sentence tells the agent what capability the skill provides.
The second sentence lists concrete triggers in the form of file types,
keywords, and user phrasings.

---

## Third-person, imperative voice

The description is injected into the system prompt. Voice consistency
matters.

**Correct (third person, imperative):**

```yaml
description: Processes Excel files and generates reports. Use when...
```

**Wrong (first person):**

```yaml
description: I can help you process Excel files when...
```

**Wrong (second person):**

```yaml
description: You can use this to process Excel files when...
```

The third-person imperative reads as a statement about the skill itself,
which is how the agent's selection mechanism interprets it. First-person
or second-person formulations cause subtle matching problems.

---

## Pushy descriptions

The most common skill failure mode is **undertriggering** — the agent has
the right skill available but does not load it because the description
does not push hard enough.

The fix is to write descriptions that are explicitly broad about triggers,
listing many phrasings and contexts, including cases where the user does
not name the skill's domain directly.

**Underpushed (default behavior):**

```yaml
description: Build dashboards to display internal Anthropic data.
```

**Pushed (corrected):**

```yaml
description: >
  Build simple, fast dashboards for internal Anthropic data. Use whenever
  the user mentions dashboards, data visualization, internal metrics, or
  wants to display any kind of company data, even if they don't explicitly
  ask for a "dashboard."
```

The pushed version explicitly tells the agent: do not wait for the literal
keyword; activate when the underlying intent appears in any plausible
phrasing.

This style is appropriate for skills that are commonly under-triggered.
For skills that already trigger reliably, do not over-push — that creates
the opposite problem of false activations.

---

## The workflow-summary anti-pattern

**Do not summarize the skill's internal workflow in its description.**

This is a hard-won empirical finding from running skills at scale. When
the description contains a workflow summary, the agent reads the
description and **acts on it directly**, skipping the body of the skill.
This is the opposite of what you want.

**Anti-pattern (workflow summary in description):**

```yaml
description: >
  Use when executing implementation plans — dispatches a subagent per task
  with code review between tasks.
```

A skill with this description will frequently see the agent perform a
single code review between tasks, even though the skill's body clearly
specifies two reviews (spec compliance, then code quality). The agent
follows the description as if it were a complete instruction.

**Correct (what + when, no workflow detail):**

```yaml
description: >
  Executes implementation plans for features with multiple independent
  tasks. Use when implementing a planned feature or bugfix that has been
  broken into separate task units.
```

The corrected description describes the **shape** of the task ("executes
implementation plans for features with multiple independent tasks") and
the **trigger** ("when implementing a planned feature... broken into
separate task units"). It does not describe the internal steps.

**Rule of thumb:** if your description contains the words "first... then...
finally..." or describes a sequence, you have leaked workflow into the
description. Move the sequence into the body.

---

## Length and constraints

| Constraint | Value |
| --- | --- |
| Maximum length | 1024 characters |
| XML tags | Not allowed (`<` and `>` characters are problematic) |
| Practical sweet spot | 100 to 400 characters |

Descriptions shorter than 80 characters typically lack trigger density.
Descriptions longer than 600 characters become harder to scan and dilute
the matching signal.

---

## Good and bad examples

### Good

```yaml
description: >
  Extracts text and tables from PDF files, fills PDF forms, and merges
  multiple PDFs. Use when working with PDF documents or when the user
  mentions PDFs, forms, or document extraction.
```

Clear what + when, three concrete activities, three trigger contexts.

```yaml
description: >
  Generates descriptive commit messages by analyzing git diffs. Use when
  the user asks for help writing commit messages or reviewing staged
  changes.
```

Tight, specific, pushy enough to catch indirect phrasings.

```yaml
description: >
  Audits Multi-Agent System (MAS) organizational architecture independent
  of implementation tooling. Use when the user asks to audit, review,
  assess, or stress-test a MAS design covering supervisor hierarchy,
  agent roles, handoff contracts, gate systems, or governance. Triggers
  on "audit MAS architecture", "review agent organization", "vurder
  MAS-design", or any request to evaluate a MAS as an organizational
  design rather than a specific implementation.
```

Long but justified — domain-specific skill with bilingual trigger
phrases (English plus Norwegian "vurder").

### Bad

```yaml
description: Helps with documents.
```

Too vague. No what, no when.

```yaml
description: Processes data.
```

Empty signal. Will not match any specific user intent.

```yaml
description: >
  Use when executing implementation plans — dispatches a subagent per
  task with code review between tasks, then commits, then opens a PR.
```

Workflow summary in description. The agent will skip the body.

```yaml
description: I can help you with PDFs when they're tricky.
```

First-person voice. Too vague to match.

---

## How to verify trigger accuracy

After writing the description, verify it triggers correctly. The full
methodology is in `optimizing-descriptions.md` (Phase 2 reference). The
quick version:

1. Write 5-10 realistic user prompts that **should** trigger the skill.
2. Write 5-10 realistic prompts that look related but **should not**
   trigger it.
3. Run them past Claude with the skill available.
4. Adjust the description if either set fails consistently.

For Tier 1 and 2 skills, do the full 20-query train/validation eval
described in `optimizing-descriptions.md`. For Tier 3, the quick check
above is sufficient.

---

## How to make this decision explicitly

In every Mode B workflow, when filling out the 5 Quality Decisions log,
record:

```markdown
### Decision 3: Description

Final text:
[the description, verbatim]

Character count: [N / 1024]

What it does (one sentence): [...]
When to use (trigger conditions): [...]

Pushy signals included:
- [phrasing 1]
- [phrasing 2]

Workflow-summary check: [passed | adjusted to remove sequence detail]

Trigger verification: [skipped for Tier 3 | quick check passed | full
eval scheduled in Phase 4]
```

---

## Anti-patterns

- Summarizing the skill's workflow in the description. The agent will
  follow the description and skip the body.
- Writing in first person ("I can help...") or second person ("You can
  use...").
- Vague descriptions that do not communicate scope ("Helps with files",
  "Processes data").
- Descriptions that omit trigger conditions entirely.
- Descriptions over 1024 characters (will be rejected by validation).
- Descriptions with `<` or `>` characters.
- Cute or marketing language ("The best skill for X", "Lightning-fast Y").
- Trigger-only descriptions that omit what the skill actually does.

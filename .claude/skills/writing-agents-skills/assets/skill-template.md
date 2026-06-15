<!--
=============================================================================
SKILL.md Template — Canonical Scaffold for NORSAIN Skills
=============================================================================

This is the canonical SKILL.md scaffold for every new skill in the NORSAIN
ecosystem. Copy this file to `~/.claude/skills/<name>/SKILL.md` and replace
every `{{placeholder}}`. Remove the HTML comments that no longer apply.

Sections are tagged as REQUIRED, RECOMMENDED, or OPTIONAL. Removing a
REQUIRED section, or reordering sections, is an explicit deviation that
must be recorded in the Decisions Log. See `assets/template-usage.md`.

Companion references for filling out specific sections:
  - Decision 1 — Degrees of Freedom: references/degrees-of-freedom.md
  - Decision 2 — Naming:              references/naming-conventions.md
  - Decision 3 — Description:         references/writing-descriptions.md
  - Decision 4 — Progressive disclosure: references/progressive-disclosure.md
  - Decision 5 — Workflow architecture:  references/workflows-architecture.md

Delete this header block before saving.
=============================================================================
-->
---
name: {{skill-name-in-kebab-case}}
description: >
  {{One sentence describing what the skill does, third-person imperative,
  with key nouns and verbs.}} Use when {{specific trigger conditions,
  contexts, and signal phrases — list several phrasings, including
  Norwegian phrases if applicable}}.
<!--
Frontmatter rules (REQUIRED):
  - `name` must match the directory name exactly. Lowercase a-z, 0-9,
    hyphens only. No leading/trailing hyphen, no consecutive hyphens.
    No reserved words (`anthropic`, `claude`). 1-64 chars; aim for 10-30.
  - `description` uses `>` folded scalar (canonical NORSAIN style).
    Third-person imperative. State what + when. Stay under 1024 chars
    (sweet spot 100-400). No `<` or `>` characters in the body.
    Do NOT summarize the workflow ("first... then... finally...") —
    the agent will follow the description and skip the SKILL.md body.

Optional frontmatter (uncomment only when needed):

metadata:
  type: {{writing | scaffolding | auditing | analyzing | other}}

Do NOT add external-origin markers (`chainTo`, `validate`, `retrieval`,
`pathPatterns`, `bashPatterns`) unless this skill is genuinely
third-party-maintained.
-->
---

# {{Skill Display Title}}

<!--
H1 title matches the skill name in human-readable form. Title Case is
fine here even though the slug is kebab-case.
-->

## Overview

<!--
REQUIRED. 2-4 sentences. Covers:
  - What the skill produces or enables.
  - In-scope and out-of-scope, briefly.
  - Where the artifact lives if applicable (path convention).

Do NOT explain general background the agent already knows (what HTTP is,
what a README is). Stay specific to this skill's contribution.
-->

{{One paragraph: what this skill produces or enables, and the boundary
of its scope.}}

{{Optional second paragraph: where the artifact lives, or what
adjacent skills handle related concerns.}}

## When to use this skill

<!--
RECOMMENDED. Explicit trigger conditions and explicit non-triggers.
This is where you communicate WHEN to activate beyond what the
description already says. Use a bullet list when there are clear
discrete signals; use prose when the trigger is more nuanced.

For user-initiated-only skills, state that explicitly here AND in the
description. Example: "USER-INITIATED ONLY. Do not auto-trigger."
-->

Trigger this skill when:

- {{Concrete user phrasing or signal 1}}
- {{Concrete user phrasing or signal 2}}
- {{Concrete user phrasing or signal 3}}

Do not trigger for:

- {{Adjacent task that belongs to a different skill}}
- {{Out-of-scope variant}}

## Quick Start

<!--
RECOMMENDED for Tier 1 and Tier 2. OPTIONAL for Tier 3 reference skills
where there is no "flow" to start.

A numbered list of 3-7 steps that takes the agent from invocation to
first meaningful output. Each step is one verb-led sentence. Reference
files/workflows by relative path.
-->

1. {{Step 1 — verb-led, references a reference or workflow file by path}}.
2. {{Step 2}}.
3. {{Step 3}}.
4. {{Step 4 — typically loads a workflow or executes the main action}}.
5. {{Step 5 — verification or handoff}}.

## Workflows

<!--
OPTIONAL — include only when this skill uses progressive disclosure
Pattern 3 (workflow split) with two or more workflow files in
`workflows/`. If everything fits inline, delete this section entirely.

Each row points to one file. The agent loads only the workflow that
matches the user's intent.
-->

| File | Purpose | Load when |
| --- | --- | --- |
| `workflows/{{workflow-a.md}}` | {{one-line purpose}} | {{trigger condition}} |
| `workflows/{{workflow-b.md}}` | {{one-line purpose}} | {{trigger condition}} |

## References

<!--
RECOMMENDED whenever the skill bundles `references/` files. Skip the
section only for pure Pattern 1 (inline) skills with no references/
directory.

Every file in `references/` MUST appear here. Dead reference files are
a final-review failure (item 4.6).

"Load when" should describe the exact moment in the workflow where the
agent benefits from loading the file — not a generic "when needed".
-->

| File | Load when |
| --- | --- |
| `references/{{file-a.md}}` | {{exact moment in the workflow}} |
| `references/{{file-b.md}}` | {{exact moment in the workflow}} |

## Assets

<!--
OPTIONAL. Include when the skill bundles templates, checklists, or
other reusable artifacts in `assets/`. Delete the section if there
is no assets/ directory.
-->

| File | Purpose |
| --- | --- |
| `assets/{{template.md}}` | {{what the asset is and how it is used}} |

## Examples

<!--
OPTIONAL. Include when concrete worked examples in `examples/` clarify
the skill's output format. Delete if the skill has no examples/
directory.
-->

| File | What it shows | Load when |
| --- | --- | --- |
| `examples/{{example-a.md}}` | {{what it demonstrates}} | {{when to load}} |

## Anti-patterns

<!--
REQUIRED. Bullet list of mistakes the agent might make if not warned.
Each bullet is one sentence in the form "Doing X — [why it fails]" or
"Treating X as Y when..." Use this section to encode the lessons
learned from baseline RED runs (Tier 1) or scenario evals (Tier 2).

Aim for 5-12 bullets. Fewer feels under-engineered for Tier 1; more
becomes hard to scan.
-->

- {{Anti-pattern 1 — what goes wrong and why}}.
- {{Anti-pattern 2}}.
- {{Anti-pattern 3}}.
- {{Anti-pattern 4}}.
- {{Anti-pattern 5}}.

<!--
=============================================================================
Tier-specific additions
=============================================================================

For Tier 1 skills (behavioral / discipline / agent-shaping), the body
MUST also include:

  - A "Red flags" section: thought patterns that signal the agent is
    rationalizing its way out of the skill's rule.
  - A "Rationalization table": two columns (Thought | Reality) that
    plug specific escape hatches observed in the baseline RED run.
  - A "Spirit vs letter" line stating that the rule applies whenever
    its purpose is in play, not only when its literal trigger fires.

For Tier 2 skills, these are recommended but not blocking.
For Tier 3 reference skills, omit them.

See `references/tdd-loop.md` for full tier-specific requirements.
=============================================================================
-->

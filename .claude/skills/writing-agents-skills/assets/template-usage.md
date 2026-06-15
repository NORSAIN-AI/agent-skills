# Skill Template Usage

How to use `assets/skill-template.md` and when deviations from it are
allowed. The template is the canonical SKILL.md scaffold for every new
NORSAIN skill.

## Contents

- Purpose
- Mandatory vs optional sections
- Folder structure selection
- Frontmatter canonical style
- Deviation protocol
- Retrofit policy

## Purpose

The template exists to eliminate accidental form variation across
skills. Before it, SKILL.md files diverged in section ordering,
heading wording, frontmatter style, and folder presence — even when
the underlying intent was the same. The template makes the default
form explicit and turns any deviation into a recorded decision.

## Mandatory vs optional sections

| Section | Status | Applies to |
| --- | --- | --- |
| Frontmatter (`name`, `description`) | REQUIRED | Every skill |
| `# {{title}}` H1 | REQUIRED | Every skill |
| `## Overview` | REQUIRED | Every skill |
| `## When to use this skill` | RECOMMENDED | Every skill; mandatory if description does not fully cover trigger conditions |
| `## Quick Start` | RECOMMENDED | Tier 1 and Tier 2; optional for Tier 3 reference skills |
| `## Workflows` | OPTIONAL | Include only when Pattern 3 (workflow split) is used |
| `## References` | RECOMMENDED | Include whenever a `references/` directory exists |
| `## Assets` | OPTIONAL | Include whenever an `assets/` directory exists |
| `## Examples` | OPTIONAL | Include whenever an `examples/` directory exists |
| `## Anti-patterns` | REQUIRED | Every skill |

REQUIRED sections may not be removed. Reordering REQUIRED sections is
a deviation. Omitting RECOMMENDED sections is a deviation when the
tier rule says they apply. OPTIONAL sections may be included or
omitted freely based on the skill's actual structure.

## Folder structure selection

Folder presence is driven by Decision 4 (Progressive Disclosure). The
template assumes you have already made that decision. Map the four
patterns to folder presence:

| Pattern | `workflows/` | `references/` | `assets/` | `evals/` |
| --- | --- | --- | --- | --- |
| 1 — All inline | no | no | no | tier-dependent |
| 2 — Reference split | no | yes | maybe | tier-dependent |
| 3 — Workflow split | yes | usually | maybe | tier-dependent |
| 4 — Domain split | no | yes (by domain) | maybe | tier-dependent |

`evals/` is governed by tier, not by Decision 4. See
`references/tdd-loop.md`.

Do not create subdirectories that will not be populated. An empty
`workflows/` or `assets/` is final-review failures 4.6 / 5.3 / 6.2
(dead files / orphan directories).

## Frontmatter canonical style

The template uses these canonical choices. Deviating from them is
allowed but must be justified in the Decisions Log.

| Aspect | Canonical | Rationale |
| --- | --- | --- |
| `description` block style | `>` folded scalar | Reads naturally as one paragraph; preserves line wraps without forcing single-line. |
| `description` voice | Third-person imperative | Matches the agent's selection mechanism. |
| `description` content | what + when in that order | Aligns with Anthropic and NORSAIN convention. |
| `metadata:` block | Omitted by default | Add only when an explicit `type:` aids discovery. |
| External-origin markers | Never added | Reserved for genuine third-party-maintained skills. |

Observed historical variations (single-line description, `|` literal,
explicit `metadata:` block in skills that did not need it) are
considered legacy. New skills follow the canonical style; existing
skills are not retrofitted just for style.

## Deviation protocol

A deviation from the template is acceptable when the skill's nature
genuinely demands it. The protocol:

1. Identify which template rule is being broken (REQUIRED section
   removed, sections reordered, canonical frontmatter style changed,
   etc.).
2. Add a row to the Decisions Log:

   ```markdown
   ### Template deviation

   Rule broken: {{which template rule}}
   Reason: {{specific reason this skill cannot follow the rule}}
   Reviewed: {{date}}
   ```

3. The `final-review` workflow (item 3.X) verifies that any
   structural deviation has a matching Decisions Log entry. Missing
   justification is a BLOCKED finding.

Style preferences ("I prefer 'Why' to 'Overview'") are not valid
deviation reasons. The template's section names are part of the
canonical form precisely so the ecosystem reads consistently.

## Retrofit policy

Existing skills authored before this template was introduced are NOT
retrofitted to match it.

Retrofit only when:

- A Mode C `maintaining` workflow is already touching the skill's
  structure for an independent reason, AND
- The retrofit can be done with minimum-diff surgical changes (no
  semantic rewrites).

Cosmetic-only retrofits across the ecosystem are explicitly out of
scope. They produce noise in git history and risk breaking skills
whose form was load-bearing in subtle ways.

## How the template integrates with the workflows

- `workflows/mode-b-creating.md` Phase 4 starts SKILL.md drafting from
  this template. Skipping the template is a deviation that must be
  recorded.
- `workflows/mode-c-maintaining.md` consults the template when a
  refactor changes section order or frontmatter style.
- `workflows/mode-a-fixing.md` does NOT retrofit to the template
  automatically. A FAIL that explicitly cites template conformance
  is the only Mode A trigger for template-driven changes.
- `assets/skill-quality-checklist.md` includes a template-conformance
  check (item 3.11) that the `final-review` workflow walks through.

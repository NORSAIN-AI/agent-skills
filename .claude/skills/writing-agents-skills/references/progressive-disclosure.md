# Progressive Disclosure

How to structure a skill so the agent loads exactly the right amount of context at each stage.

The wrong disclosure pattern wastes the agent's context window on irrelevant content or, worse, leaves needed content unloaded when the agent has to act on it.

---

## Contents

- The three loading tiers
- The four disclosure patterns
- Pattern 1: All inline
- Pattern 2: Reference split
- Pattern 3: Workflow split (NORSAIN convention)
- Pattern 4: Domain split
- Choosing a pattern
- One level deep, always
- Table of contents in long references
- How to make this decision explicitly
- Anti-patterns

---

## The three loading tiers

Every skill has three loading tiers determined by the file structure:

| Tier | What | When loaded | Approximate size |
| --- | --- | --- | --- |
| Metadata | `name` and `description` from frontmatter | Always, all skills | ~100 tokens per skill |
| SKILL.md body | Full SKILL.md content | When the agent decides to activate this skill | Under 5000 tokens (target <500 lines) |
| Bundled resources | Files in `workflows/`, `references/`, `assets/`, `scripts/` | When SKILL.md tells the agent to load them | Unlimited; loaded on demand |

The disclosure pattern decides what goes where. Every line in SKILL.md
competes with conversation history and other context. Every line in a
reference file is free until the agent loads it.

---

## The four disclosure patterns

NORSAIN recognizes four distinct disclosure patterns. Pick one explicitly
for each new skill.

### Pattern 1: All inline

Everything lives in `SKILL.md`. No subdirectories.

```text
my-skill/
└── SKILL.md
```

**When to use:**
- Skill is small (target SKILL.md under 200 lines).
- One linear flow, no branching workflows.
- No heavy reference material.
- No reusable scripts.

**Example:**
- A simple "extract metadata from this file format" skill.
- A short style guide.

---

### Pattern 2: Reference split

SKILL.md holds the workflow. Reference files hold deep technical material
that is loaded only when needed.

```text
my-skill/
├── SKILL.md
└── references/
    ├── api-details.md
    ├── error-handling.md
    └── advanced-features.md
```

**When to use:**
- Skill is larger than 200 lines and growing.
- Workflow is linear but uses different reference material at different
  points.
- Heavy technical detail (API specs, schemas) that not all invocations
  need.

**Example:**
- A library wrapper skill where SKILL.md is the workflow and each
  reference is a specific API surface.

---

### Pattern 3: Workflow split (NORSAIN convention)

SKILL.md is a dispatcher. Distinct execution paths each live in their
own workflow file.

```text
my-skill/
├── SKILL.md                         # workflow selector + cross-cutting docs
├── workflows/
│   ├── mode-a-fixing.md
│   ├── mode-b-creating.md
│   └── mode-c-maintaining.md
└── references/                      # shared references across workflows
    └── shared-concepts.md
```

**When to use:**
- Skill has two or more genuinely distinct execution paths.
- Each path is large (more than 50 lines on its own).
- The paths share some common concepts but differ in flow.
- Users invoke the skill in different operational modes.

**Example:**
- `writing-agents-skills` itself uses this pattern — `mode-a-fixing` and
  `mode-b-creating` and `mode-b-exploring` are very different
  workflows that share intake protocols and quality rules.
- A deployment skill with separate workflows for staging vs production
  vs hotfix.

**Distinction from Pattern 4 (domain split):** workflow split is about
**different ways of working**. Domain split is about **different subject
matter** within the same way of working.

---

### Pattern 4: Domain split

SKILL.md is a workflow that branches into domain-specific knowledge.
References are organized by domain, not by execution phase.

```text
bigquery-skill/
├── SKILL.md                         # query workflow + domain selector
└── references/
    ├── finance.md
    ├── sales.md
    ├── product.md
    └── marketing.md
```

**When to use:**
- One workflow that operates over different domains.
- Each domain has its own schemas, conventions, vocabulary.
- The agent only needs one domain per invocation.

**Example:**
- A multi-tenant query skill where each tenant has different table
  schemas.
- A multi-language linter where the workflow is identical but each
  language has its own rules.

---

## Choosing a pattern

| Question | Answer | Pattern |
| --- | --- | --- |
| Is SKILL.md under 200 lines and stable? | Yes | Pattern 1 (inline) |
| Multiple distinct execution paths? | Yes | Pattern 3 (workflow split) |
| One execution path, branches by subject area? | Yes | Pattern 4 (domain split) |
| One execution path, heavy technical detail? | Yes | Pattern 2 (reference split) |

Patterns can combine. A skill can use workflow split for execution paths
**and** reference split for technical detail within each workflow.

---

## One level deep, always

All bundled files must be **one level deep from SKILL.md**. Do not nest
references inside references, or workflows that load other workflows
through transitive chains.

**Correct:**

```text
my-skill/
├── SKILL.md                         # references workflows/* and references/*
├── workflows/
│   └── creating.md                  # may reference references/*, not other workflows
└── references/
    └── deep-detail.md
```

**Anti-pattern (too deep):**

```text
my-skill/
├── SKILL.md
└── references/
    ├── overview.md                  # → see api-details.md
    └── api-details.md               # → see error-handling.md
```

The agent may partially read deeply-nested chains, losing context at
each hop. Keep everything one hop from SKILL.md.

---

## Table of contents in long references

For reference files longer than approximately 100 lines, include a
contents list at the top. The agent may preview large files with `head`
and miss content if there is no map.

```markdown
# API Reference

## Contents

- Authentication and setup
- Core methods (create, read, update, delete)
- Advanced features
- Error handling
- Examples

## Authentication and setup
...
```

A short contents list lets the agent see the full scope even if it
previews only the first few dozen lines.

---

## How to make this decision explicitly

In every Mode B workflow, when filling out the 5 Quality Decisions log,
record:

```markdown
### Decision 4: Progressive Disclosure

Chosen pattern: [1 inline | 2 reference split | 3 workflow split | 4 domain split | combination]

Reasoning: [why this pattern matches the skill's shape]

Estimated SKILL.md size: [N lines]

Files planned:
- SKILL.md ([estimated lines])
- workflows/[file.md] ([estimated lines, purpose])
- references/[file.md] ([estimated lines, purpose])

One-level-deep check: [confirmed - no transitive references]

Reference files over 100 lines that need TOC: [list or "none planned"]
```

---

## Anti-patterns

- Putting everything inline when SKILL.md grows past 500 lines. Split.
- Splitting prematurely. A 100-line SKILL.md does not need references.
- Nesting references (reference A loads reference B loads reference C).
- Using `workflows/` for what is really reference content. Workflows
  are execution paths, not technical documentation.
- Using `references/` for what is really domain branching. Domain
  branching needs Pattern 4 organization, not generic references/.
- Forgetting the table of contents in references over 100 lines.
- Referencing files that do not exist, or pointing to wrong paths.
- Bundling files the skill never actually loads. If the skill body
  never tells the agent to read it, the file is dead weight.

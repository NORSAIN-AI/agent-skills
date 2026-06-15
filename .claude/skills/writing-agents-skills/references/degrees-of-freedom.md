# Degrees of Freedom

How much latitude a skill grants the agent at each instruction point.

The wrong setting is the most common cause of unreliable skill output. Too much freedom causes drift; too little causes brittle failure on unexpected inputs.

---

## Contents

- The three levels
- The fragility test
- Mixed-level skills
- Defaults, not menus
- Procedures over declarations
- Anti-patterns

---

## The three levels

### High freedom
**Instruction style:** Heuristic guidance with reasoning, not prescription.

**Use when:**
- Multiple valid approaches exist.
- Context determines the right path.
- The agent's judgment is more reliable than a fixed rule.

**Example:**

```markdown
## Code review process

1. Analyze structure and organization.
2. Check for potential bugs and edge cases.
3. Suggest improvements for readability and maintainability.
4. Verify adherence to project conventions.
```

The agent decides how to weight each concern based on what it sees.

---

### Medium freedom
**Instruction style:** Preferred pattern with configurable parameters.

**Use when:**
- A clear default exists but variation is acceptable.
- Configuration affects behavior in predictable ways.
- The task has known shape but unknown details.

**Example:**

````markdown
## Generate report

Use this template. Customize sections as needed:

```python
def generate_report(data, format="markdown", include_charts=True):
    # Process data
    # Generate output in specified format
    # Optionally include visualizations
```
````

The structure is fixed; the parameters flex.

---

### Low freedom
**Instruction style:** Specific scripts, exact commands, few or no parameters.

**Use when:**
- Operations are fragile or error-prone.
- Consistency is critical (regulatory, security, reproducibility).
- A specific sequence must be followed.

**Example:**

````markdown
## Database migration

Run exactly this script:

```bash
python scripts/migrate.py --verify --backup
```

Do not modify the command. Do not add flags. Do not skip the verify or
backup phases.
````

The agent has no latitude. The instruction is a guardrail.

---

## The fragility test

Decide the freedom level by asking: **what is the cost of getting this wrong?**

| Cost of wrong choice | Freedom level |
| --- | --- |
| Suboptimal output, fixable in conversation | High |
| Wasted time, but recoverable | Medium |
| Data loss, security breach, irreversible action | Low |

Imagine the agent as a robot on a path:

- **Open field, no hazards:** many paths lead to success. High freedom.
  Example: code review where context determines emphasis.
- **Narrow ridge with cliffs on both sides:** one safe path. Low freedom.
  Example: production database migration that must run in exact sequence.
- **Path with some hazards, multiple safe routes:** medium freedom. Example:
  report generation where format matters but content is flexible.

---

## Mixed-level skills

Most non-trivial skills mix freedom levels. A skill that authors content,
validates it, then deploys it may use:

- **High freedom** for content authoring (creative task).
- **Medium freedom** for validation (configurable strictness).
- **Low freedom** for deployment (must follow exact sequence).

Calibrate each section independently. State the level explicitly in the
skill's design log so readers and maintainers know the intent.

---

## Defaults, not menus

When multiple approaches could work, **pick a default and mention alternatives
briefly**. Do not present all options as equal.

**Anti-pattern (menu):**

```markdown
You can use pypdf, pdfplumber, PyMuPDF, or pdf2image — pick whichever
seems best for your use case.
```

**Correct (default with escape hatch):**

````markdown
Use pdfplumber for text extraction:

```python
import pdfplumber
```

For scanned PDFs requiring OCR, use pdf2image with pytesseract instead.
````

The agent reads the default and uses it. The escape hatch is there for
clearly-different cases, not as an invitation to compare.

---

## Procedures over declarations

A skill should teach the agent **how to approach** a class of problems, not
**what to produce** for a specific instance.

**Anti-pattern (declarative answer):**

```markdown
Join the orders table to customers on customer_id, filter where region =
'EMEA', and sum the amount column.
```

This is only useful for one specific query.

**Correct (reusable method):**

```markdown
1. Read the schema from references/schema.yaml to find relevant tables.
2. Join tables using the _id foreign key convention.
3. Apply any filters from the user's request as WHERE clauses.
4. Aggregate numeric columns as needed and format as a markdown table.
```

This generalizes to any analytical query.

Output format templates and tool-specific commands are still valuable — the
point is that the **approach** must generalize even when individual details
are specific.

---

## How to make this decision explicitly

In every Mode B workflow, when filling out the 5 Quality Decisions log, record:

```markdown
### Decision 1: Degrees of Freedom

Skill section | Freedom level | Reasoning
--- | --- | ---
[Section name] | high/medium/low | [why this level matches the fragility]
[Section name] | high/medium/low | [why this level matches the fragility]
```

Even if the skill has only one freedom level throughout, state it explicitly
with reasoning. The reasoning is what prevents accidental drift later.

---

## Anti-patterns

- Defaulting to high freedom everywhere because it "feels flexible." High
  freedom on fragile operations causes failures that are expensive to debug.
- Defaulting to low freedom everywhere because it "feels safe." Low freedom
  on creative tasks produces wooden, formulaic output and frustrates the
  agent's actual strengths.
- Mixing levels without stating which is which. The reader cannot tell
  whether a deviation is a bug or an intended flexibility.
- Presenting menus of equal options instead of a default. The agent will
  pick inconsistently across runs.
- Writing instance-specific declarations (this exact query, this exact file)
  instead of reusable procedures.

---

## Worked examples

For three concrete examples of skill sections at high, medium, and low
freedom — drawn from a single hypothetical `deploying-service` skill —
see `examples/degrees-of-freedom-examples.md`. Load it when the right
level for a particular section is non-obvious.

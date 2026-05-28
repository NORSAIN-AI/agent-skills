---
diataxis: reference
doc-type: component-overview
---

# References Component

**Component:** references/
**HLD reference:** [HLD-AGENT-SKILLS-002](../docs/reference/HLD-agent-skills-repository.md), section 5
**Status:** Placeholder — Wave 1 skeleton only

This directory holds supporting cross-cutting material that skills reference but that should not be duplicated inside individual skill directories.

## Distinction from docs/reference/

| Path | Purpose |
|------|---------|
| `docs/reference/` | Human-readable Diataxis reference documents (HLD, architecture, specifications) |
| `references/` | Cross-cutting supporting assets consumed by skills at runtime (external specifications, shared schemas, vendor documents) |

Skills link to material here when the same source is cited by three or more skills, or when the source is large enough that duplicating it inside `references/sources.md` per skill would bloat the repository.

## Status

Empty at Wave 1 establishment. Populated as shared reference material accumulates across skills.

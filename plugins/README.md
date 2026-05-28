---
diataxis: reference
doc-type: component-overview
---

# Plugins Component

**Component:** plugins/
**HLD reference:** [HLD-AGENT-SKILLS-002](../docs/reference/HLD-agent-skills-repository.md), section 5
**Status:** Placeholder — Wave 1 skeleton only

This directory contains runtime-specific packaging structures. Plugins are **derived, read-only distribution artifacts** — they package approved skills from `skills/` for consumption by a specific agent runtime. They are never the source of truth for skill content.

## Principle

Skills Before Plugins: the authoritative skill definition always lives in `skills/<domain>/<skill-name>/SKILL.md`. Plugin packs are generated from that source. A change to a plugin must trace back to a change in `skills/`.

## Structure

```
plugins/
└── claude-code/     # Claude Code plugin pack (future: generated from skills/)
```

## Status

`plugins/claude-code/` is a placeholder. The generation mechanism and pack format will be defined in a future ADR once the first set of active skills (Wave 2) are ready for distribution.

## Trust level

Lower trust than `governance/` and `skills/`. Agent runtimes receive read-only access to plugin packs. No secrets, tokens, or credentials may be stored here.

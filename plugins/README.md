---
diataxis: reference
doc-type: component-overview
---

# Plugins Component

**Component:** plugins/
**HLD reference:** [HLD-AGENT-SKILLS-002](../docs/reference/HLD-agent-skills-repository.md), section 5
**Status:** Active — `claude-code/git-workflow` is the first production pack

This directory contains runtime-specific packaging structures. Plugins are **derived, read-only distribution artifacts** — they package approved skills from `skills/` for consumption by a specific agent runtime. They are never the source of truth for skill content.

## Principle

Skills Before Plugins: the authoritative skill definition always lives in `skills/<domain>/<skill-name>/SKILL.md`. Plugin packs are generated from that source. A change to a plugin must trace back to a change in `skills/`.

## Structure

```
plugins/
└── claude-code/
    └── git-workflow/   # Hooks + tests; skill source in skills/integrations/git-workflow/
```

## Installed packs

| Pack | Skill source | Install runbook |
|------|--------------|-----------------|
| `claude-code/git-workflow` | `skills/integrations/git-workflow/` | [git-workflow-plugin.md](../docs/runbooks/git-workflow-plugin.md) |

Future packs may be generated from `skills/`; git-workflow was migrated from the retired `git-workflow-skill` repo (ADR-0003).

## Trust level

Lower trust than `governance/` and `skills/`. Agent runtimes receive read-only access to plugin packs. No secrets, tokens, or credentials may be stored here.

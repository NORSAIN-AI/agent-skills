# Project Mandate

Scope authority for this repository.

Agents must treat the Non-Goals and Constraints as binding. If a requested action violates them, stop, explain why, and record the item as blocked or out of scope instead of proceeding.

| Field | Value |
| --- | --- |
| Purpose | This repository is the working place for discovering, drafting, reviewing, testing, and maturing reusable agent skills. |
| Scope | Skill ideas, skill drafts, SKILL.md files, skill templates, examples, lightweight review notes, simple validation checks, and indexes that help track skill status. |
| Non-Goals | This repo does not package Claude Code plugins, manage plugin releases, build an agent runtime, store private secrets, or claim that unfinished skills are production-ready. |
| Current Phase | Phase 1: clean up repository structure and establish the basic skill workflow. |
| Success Criteria | The repo has clear documentation, a simple skill status model, a usable skill index, cleaned-up setup material, and a clear path from idea to mature skill. |
| Constraints | Use plain language. Do not add heavy process, complex governance, ADR requirements, or CI claims unless they already exist and are actually used. Do not invent eval scores, security status, tool support, or maturity claims. |
| Operator Decisions | This repo is for developing skills. Mature skills may later be copied, adapted, or packaged in the separate Claude Code plugin repository. Plugin packaging decisions happen in the plugin repo, not here. |

## Skill Workflow

The repo should support this practical workflow:

1. Capture a skill idea.
2. Check whether an existing skill already covers the need.
3. Draft the skill in a clear folder with a `SKILL.md`.
4. Add examples, references, or scripts only when they are useful.
5. Review the skill against simple criteria.
6. Mark the skill as mature only after it has been tested on real tasks.
7. Consider mature skills for later reuse in agents or packaging in the plugin repo.

## Skill Status Values

Use these statuses unless the repo later needs something more detailed:

```text
idea
draft
review-ready
mature
deprecated
```

| Status | Meaning |
| --- | --- |
| idea | A possible skill worth exploring. |
| draft | A skill is being written or shaped. |
| review-ready | The skill is ready for operator review. |
| mature | The skill has been reviewed and tested enough to reuse. |
| deprecated | The skill should no longer be used except for reference. |

## Relationship To Plugin Repo

claude-code-skills develops reusable skills.

The separate Claude Code plugin repo packages plugins.

A mature skill from this repo may later be copied or adapted into a plugin, but this repo should not take on plugin packaging, plugin release management, or plugin runtime concerns.

## How To Use This File

Keep this file short.
Update it when the purpose or boundaries of the repo change.
Do not use old setup documents as active instructions unless they have been reviewed and updated.
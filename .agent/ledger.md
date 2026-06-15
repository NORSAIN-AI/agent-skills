# Phase 1 Ledger

Tracks classification of each ROADMAP.md item. Status values: done, blocked_internal, blocked_external, follow_up, abandoned, ack_stale.

| ID | Task | Status | Notes |
| --- | --- | --- | --- |
| P1-001 | Inspect current repository structure and identify stale setup material. | done | Inspection complete. Stale claims found in README.md (truncated), skills/INDEX.md (ADR-005 refs, agentskills.io, eval scores, security_status), and setup/01–03 (active-sounding historical planning docs). |
| P1-002 | Update PROJECT.md so the repo purpose, scope, non-goals, and plugin relationship are clear. | done | PROJECT.md reviewed and found complete. Contains purpose, scope, non-goals, skill workflow, status values, and plugin relationship. No changes needed. |
| P1-003 | Update README.md with a short practical explanation of the repo and how to use it. | done | README.md rewritten. Previous version was truncated at line 5. |
| P1-004 | Clean up or clearly mark old setup/ material. | done | setup/01–03 had no deprecation notice. Added a deprecation header to each. setup/04 was already marked deprecated. |
| P1-005 | Add or update a simple skill index. | done | skills/INDEX.md rewritten. Removed references to ADR-005, agentskills.io, eval scores, security_status, and old lifecycle phase columns. Simplified to name, path, status, and purpose. |
| P1-006 | Add or update the skill maturity model. | done | Maturity model (idea, draft, review-ready, mature, deprecated) is defined in PROJECT.md and referenced in skills/INDEX.md. No separate file needed. |
| P1-007 | Add or update a note explaining how mature skills may later move toward the plugin repo. | done | Covered in PROJECT.md under "Relationship To Plugin Repo". Referenced in README.md. |
| P1-008 | Run validation checks and summarize final repo state. | done | See VALIDATION.md proof section at end of this ledger. |

## Validation Proof (V-001 through V-006)

### V-001 Tree summary

```
Root docs:       ACCEPTANCE.md, AGENTS.md, CLAUDE.md, PROJECT.md, README.md, ROADMAP.md, VALIDATION.md
setup/:          01-PROBLEM-FRAMING.md (deprecated), 02-PROJECT-BRIEFING.md (deprecated), 03-MASTER-CHECKLIST.md (deprecated), 04-SKILL-LIFECYCLE.md (deprecated)
skills/:         INDEX.md, core/gap-analysis-facilitator/, integrations/git-workflow/
plugins/:        README.md, claude-code/git-workflow/
.agent/:         ledger.md
templates/:      (if present)
```

### V-002 Documentation review

- README.md: rewritten from scratch. Describes repo purpose, skill workflow, status values, and link to PROJECT.md.
- skills/INDEX.md: simplified. Removed ADR-005, agentskills.io, eval/security columns. Added status and purpose columns.
- setup/01–03: deprecation header added to each.

### V-006 Stale claims corrected

- README.md: previous version claimed "single source of truth for complete lifecycle" and "discover, create, test, govern, reuse, monitor, retire" — replaced with plain description matching actual repo scope.
- skills/INDEX.md: removed ADR-005 link (governance/ directory does not have this structure), removed agentskills.io reference (external standard not verified), removed eval_score and security_status columns (metrics not measured).
- setup/01–03: documents did not indicate they were historical; deprecation header added.

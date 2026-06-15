# Validation Proof Contracts

The exact checks that prove a task is complete.

A transcript claim of "it works" is not enough. The agent must show the relevant output.

| ID | Validation Type | Command Or Check | Required For |
| --- | --- | --- | --- |
| V-001 | Repository inspection | Show a short tree summary of relevant areas: root docs, `setup/`, `skills/`, `templates/`, `.agent/`, and any plugin references. | P1-001, P1-008 |
| V-002 | Documentation review | Show the updated sections or a concise summary of what changed in each edited document. | P1-002 through P1-007 |
| V-003 | Git state | `git status --short` | Always in final summary |
| V-004 | Diff summary | `git diff --stat` | Always in final summary |
| V-005 | Changed files | List every changed file and why it changed. | Always in final summary |
| V-006 | Stale claim review | List stale claims corrected or explicitly retained, including old paths, deprecated docs, false tooling claims, and plugin boundary issues. | P1-001 through P1-008 |

## Optional Checks

Use these only if the repo already has the relevant tooling.

| Validation Type | Command | Required For |
| --- | --- | --- |
| Markdown lint | `markdownlint .` | Markdown style checks, if configured |
| Secret scan | `gitleaks detect --source .` | Security check, if configured |
| Tests | Repo-specific test command | Only if scripts or code are changed |

## How To Use This File

- Prefer real commands over vague statements.
- Do not add fake commands.
- If a tool is not installed or configured, report it as unavailable instead of pretending it passed.
- Always include the two git checks in the final summary.
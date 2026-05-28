# agent-skills
> Single source of truth for the complete lifecycle of AI agent skills — discover, create, test, govern, reuse, monitor, retire.

`agent-skills` is the central repository for every reusable skill that powers NORSAIN-AI's custom agents (Orchestrator, DevSecOps Specialist, AI Security Specialist, Platform Architect, and others). It enforces a single, governed lifecycle so that skills stop being scattered prompts in chat sessions and start being modular, tested, secure, version-controlled assets. The repository implements the Ultra Lean AI Playbook for a solo DevSecOps / AI security context and is designed to scale to 50+ skills without bloat.

## Installing / Getting started

The repository contains Markdown specifications and (optionally) Python code. There is no package to install — you consume it by cloning and reading.

```shell
git clone https://github.com/NORSAIN-AI/agent-skills.git ~/projects/development/agent-skills
cd ~/projects/development/agent-skills
less setup/04-SKILL-LIFECYCLE.md
```

The first file every contributor and every AI agent must read is [`setup/04-SKILL-LIFECYCLE.md`](setup/04-SKILL-LIFECYCLE.md). It defines the eight phases (Discover, Create, Test, Govern, Version & Package, Reuse & Integrate, Monitor & Iterate, Retire) and the gates between them.

### Initial Configuration

Required:

- Git
- A POSIX shell (WSL2 on Windows, native shell on Linux/macOS)

Optional (only when a skill ships Python code):

- Python 3.11+
- A virtual environment per skill folder (`python -m venv .venv`)

No secrets, tokens, or service accounts are needed to use the repository. The CI workflow runs with read-only repository permissions.

## Developing

Authoring a new skill follows the lifecycle strictly. Ad-hoc skills outside this repository are not accepted.

```shell
git clone https://github.com/NORSAIN-AI/agent-skills.git
cd agent-skills
git checkout -b feat/<skill-name>
```

Step by step:

1. **Discover** — Run gap analysis (use the `gap-analysis-facilitator` skill) and confirm no equivalent skill exists in `skills/INDEX.md`.
2. **Create** — Copy `templates/SKILL.md.template` (when present) to `skills/<category>/<skill-name>/SKILL.md` and fill in every metadata field.
3. **Test** — Add evals, security checks, and any Python tests under the skill folder.
4. **Govern** — Open a pull request. CI runs the lifecycle gates automatically; a human or trusted agent approves before merge.

The full rule set for AI agents (Claude Code, Grok Build CLI, etc.) is in [`AGENTS.md`](AGENTS.md). The rule set for human contributors and Claude Code sessions is in [`CLAUDE.md`](CLAUDE.md).

### Building

The repository is Markdown-first. "Building" means running the same gates that CI will run, locally, before pushing.

```shell
npx --yes markdownlint-cli2 "**/*.md" "#node_modules"
docker run --rm -v "$PWD:/repo" zricethezav/gitleaks:latest detect --source /repo --no-banner
```

Both must exit `0` before opening a pull request. The lint rules are defined in [`.markdownlint.json`](.markdownlint.json); the secret-scan rules are gitleaks defaults.

### Deploying / Publishing

Skills are "deployed" by merging the pull request that introduces them. There is no separate publish step.

```shell
gh pr create --base main --title "feat(skills): add <skill-name>"
```

After merge:

1. CI re-runs `lifecycle-gates.yml` on `main`.
2. The skill becomes consumable by any agent referencing `skills/<category>/<skill-name>/SKILL.md`.
3. Semantic version tags are applied for non-trivial revisions (see lifecycle phase 5).

## Features

- Eight-phase governed lifecycle for every skill, with mandatory gates
- Required SKILL.md metadata: `version`, `status`, `lifecycle_phase`, `last_tested`, `eval_score`, `security_status`, `owners`
- Central skill registry at [`skills/INDEX.md`](skills/INDEX.md)
- CI gates: markdown lint + gitleaks secret scan, pinned action versions, read-only token
- Diátaxis documentation layout under `docs/` (tutorials, how-to, reference, explanation)
- Decision Records for every significant change, recorded under `governance/records/decisions/`
- Initiation history preserved under `setup/` (problem framing, project briefing, master checklist, lifecycle)
- Zero-secret repository: enforced via `.gitignore` and gitleaks

## Configuration

Repository-level configuration lives in four files. None of them require editing for normal contribution.

### `.markdownlint.json`
Type: `JSON`
Default: permissive baseline (MD009, MD013, MD022, MD031, MD032, MD034, MD040, MD041, MD047, MD058, MD060 disabled)

Controls which Markdown lint rules CI enforces. The baseline lets pre-existing `setup/` documents pass without retroactive reformatting. Tighten the rule set once authored documents have been revised.

### `.editorconfig`
Type: `INI`
Default: UTF-8, LF line endings, final newline, 2-space indent for Markdown / YAML, 4-space for Python

Ensures consistent formatting across editors (VS Code, Cursor, Claude Code, JetBrains).

### `.gitignore`
Type: glob list
Default: Python build artifacts, virtual environments, IDE state, OS metadata, secrets (`.env`, `*.pem`, `*.key`, `secrets/`, `private/`, `*.token`), large model files, agent logs

Defines which paths must never be committed. The secrets section is the load-bearing entry — do not weaken it.

### `.github/workflows/lifecycle-gates.yml`
Type: GitHub Actions workflow
Default: markdown lint + gitleaks on every pull request and push to `main`

The CI definition of "ready to merge". Adding a new gate (eg. CodeQL, eval harness) belongs in this file.

## Contributing

Contributions are welcome from human engineers and AI agents alike. Fork the repository, work on a feature branch, and open a pull request against `main`.

Before opening a PR, you must:

- Have read [`setup/04-SKILL-LIFECYCLE.md`](setup/04-SKILL-LIFECYCLE.md) end to end
- Use [`templates/SKILL.md.template`](templates/) (when present) for any new skill — never invent a structure
- Run the local gates from the "Building" section above
- Record significant decisions under `governance/records/decisions/` using the `writing-decision-records` skill

AI agents must additionally comply with [`AGENTS.md`](AGENTS.md). Human contributors working through Claude Code sessions must additionally comply with [`CLAUDE.md`](CLAUDE.md).

## Links

- Repository: https://github.com/NORSAIN-AI/agent-skills
- Issue tracker: https://github.com/NORSAIN-AI/agent-skills/issues
  - For sensitive bugs (security vulnerabilities, leaked secrets, supply-chain concerns), email `hs@norsain.com` directly instead of filing an issue. Coordinated disclosure is appreciated.
- Lifecycle process: [`setup/04-SKILL-LIFECYCLE.md`](setup/04-SKILL-LIFECYCLE.md)
- Skill registry: [`skills/INDEX.md`](skills/INDEX.md)
- Agent rules: [`AGENTS.md`](AGENTS.md)
- Related projects:
  - Ultra Lean AI Playbook (operating model — internal)
  - NORSAIN governance: `~/projects/governance/` (internal)

## Licensing

The code and documentation in this project are licensed under the MIT License. The full text is in [`LICENSE`](LICENSE). Copyright (c) 2026 NORSAIN-AI (Henrik Strand).

# Security

## Secret policy

- Never commit secrets, tokens, API keys, or credentials.
- Document non-secret variables in `.env.example` only.
- Follow the NORSAIN secret-handling policy: `management/management-systems/docs/policies/secret-handling-policy.md`

## Scanning

- Pre-commit runs the official [gitleaks](https://github.com/gitleaks/gitleaks) hook after `just setup`.
- CI runs `gitleaks/gitleaks-action@v2` on every push and pull request.

## Reporting

Report security issues to the repository owner (NORSAIN AI).

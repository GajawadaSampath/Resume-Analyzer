# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

We take the security of Resume Analyzer seriously. If you believe you have found a security vulnerability, please report it to us as described below.

**Please do not report security vulnerabilities through public GitLab issues.**

Instead, please report them via email to the project maintainers.

You should receive a response within 48 hours. If for some reason you do not, please follow up via email to ensure we received your original message.

## What to Include

Please include the following information:

- Type of issue (e.g., buffer overflow, SQL injection, cross-site scripting, etc.)
- Full paths of source file(s) related to the manifestation of the issue
- The location of the affected source code (tag/branch/commit or direct URL)
- Any special configuration required to reproduce the issue
- Step-by-step instructions to reproduce the issue
- Proof-of-concept or exploit code (if possible)
- Impact of the issue, including how an attacker might exploit it

## Security Best Practices

### For Developers

1. **Never commit secrets** — API keys, passwords, and tokens must never be committed to the repository.
2. **Use `.env.example`** — Provide example environment variables without real values.
3. **Run security scans** — Use `bandit -r .` before committing code.
4. **Keep dependencies updated** — Run `pip-audit` regularly to check for vulnerable dependencies.
5. **Use pre-commit hooks** — These include security checks that run automatically.

### For Users

1. **Run locally** — This application is designed to run fully offline on your local machine.
2. **No data transmission** — Your resume data never leaves your computer.
3. **Verify dependencies** — Only install packages from trusted sources (PyPI).
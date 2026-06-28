# AI Agents & Automation Guide

## Overview

This document describes how AI agents and automation tools interact with the Resume Analyzer project. It serves as a guide for LLM-based coding assistants, CI/CD bots, and automated tooling.

## Repository Structure for Agents

```
resume-analyzer/
├── app.py              # Main Streamlit application
├── parser.py           # PDF parsing module
├── matcher.py          # Skill matching logic
├── output.py           # Output formatting & suggestions
├── pyproject.toml      # Project config & tool settings
├── .gitlab-ci.yml      # CI/CD pipeline
├── .pre-commit-config.yaml  # Pre-commit hooks
├── tests/              # Test suite
├── specs/              # Feature specifications
└── .specify/           # Spec-kit configuration
```

## Agent Capabilities

### Code Quality Agents

| Agent | Tool | Purpose |
|-------|------|---------|
| Linter | ruff | Code linting and formatting |
| Type Checker | mypy | Static type checking |
| Security Scanner | bandit | Security vulnerability detection |
| Dependency Auditor | pip-audit | Dependency vulnerability scanning |
| Dead Code Finder | vulture | Detect unused code |

### CI/CD Agents

The `.gitlab-ci.yml` pipeline defines automated agents that run on every push:

1. **ruff-lint** — Enforces code style and quality
2. **mypy-type-check** — Validates type annotations
3. **bandit-security** — Scans for security issues
4. **dependency-audit** — Checks for vulnerable dependencies
5. **pytest-test** — Runs test suite with coverage enforcement

### Pre-commit Agents

The `.pre-commit-config.yaml` hooks run automatically before each commit:

- ruff (lint + format)
- mypy (type checking)
- bandit (security)
- Trailing whitespace removal
- YAML/TOML/JSON validation
- Large file detection
- Private key detection

## Agent Instructions

### For LLM Coding Assistants

When modifying this codebase:

1. Run `ruff check .` and `ruff format .` after changes
2. Ensure `pytest` passes with >= 80% coverage
3. Update `CHANGELOG.md` for significant changes
4. Keep all existing functionality working
5. Follow the existing code patterns

### For Automated Bots

- **Dependency updates**: Use `pip-audit` to check for vulnerabilities
- **Security scanning**: Run `bandit -r .` before releases
- **Coverage checks**: Ensure `pytest --cov-fail-under=80` passes

## Environment Variables

See `.env.example` for required environment variables. Never commit actual secrets.

## Versioning

This project follows [Semantic Versioning](https://semver.org/). See `CHANGELOG.md` for version history.
# Contributing to Resume Analyzer

We love your input! We want to make contributing to this project as easy and transparent as possible.

## Development Process

1. Fork the repo and create your branch from `main`.
2. If you've added code that should be tested, add tests.
3. If you've changed APIs, update the documentation.
4. Ensure the test suite passes.
5. Make sure your code lints.
6. Issue that pull request!

## Code Style

- We use [ruff](https://github.com/astral-sh/ruff) for linting and formatting.
- Run `ruff check .` and `ruff format .` before committing.
- Type hints are encouraged using Python type annotations.

## Testing

- Run tests with: `pytest`
- Run tests with coverage: `pytest --cov=.`
- Coverage must be at least 80%.

## Security

- Run `bandit -r .` to check for security issues.
- Never commit secrets, API keys, or passwords.
- Use `.env.example` for environment variable templates.

## Pre-commit Hooks

We use pre-commit hooks to ensure code quality:

```bash
pip install pre-commit
pre-commit install
```

## Pull Request Process

1. Update the README.md with details of changes if needed.
2. Update the CHANGELOG.md with details of changes.
3. The PR will be merged once you have the sign-off of maintainers.

## Any contributions you make will be under the MIT Software License

When you submit code changes, your submissions are understood to be under the same [MIT License](LICENSE) that covers the project.

## Report bugs using GitHub's issues

We use GitLab issues to track public bugs. Report a bug by opening a new issue.

## Write bug reports with detail, background, and sample code

**Great Bug Reports** tend to have:

- A quick summary and/or background
- Steps to reproduce
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)
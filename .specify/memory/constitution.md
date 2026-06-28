# Resume Analyzer — Project Constitution

## Mission
Build an offline AI-powered resume analyzer that helps students and job seekers understand how well their resume matches job descriptions and get actionable improvement suggestions.

## Core Principles

1. **Offline-First** — All processing must happen locally. No external APIs, no data leaving the user's machine.
2. **Simplicity** — Keep the codebase simple and maintainable. Avoid unnecessary abstractions.
3. **Accessibility** — The tool should be usable by anyone with basic computer skills.
4. **Privacy** — User resume data must never be transmitted or stored externally.
5. **Quality** — Code must be tested, linted, and type-checked before merging.

## Technical Decisions

- **Language**: Python 3.10+
- **UI Framework**: Streamlit for rapid prototyping and easy deployment
- **PDF Parsing**: pdfplumber for reliable text extraction
- **Matching**: Rule-based skill matching using a predefined dictionary
- **Testing**: pytest with coverage minimum 80%

## Architecture Principles

- **Separation of Concerns**: Each module has a single responsibility
- **Defensive Programming**: Validate inputs, handle errors gracefully
- **Performance**: Keep operations fast and lightweight
- **Maintainability**: Code should be self-documenting with clear naming

## Safety Rules for AI Changes

1. Never modify `app.py` without updating the corresponding test suite
2. Always run `pytest` after any code change
3. Ensure backward compatibility for all public API functions
4. Never remove or rename files without explicit user approval
5. Keep all existing functionality working when adding new features
6. Follow the existing code patterns and naming conventions
7. Update `CHANGELOG.md` for significant changes
8. Run `ruff check .` and `ruff format .` after changes

## Development Workflow

1. Feature specifications are written in `specs/` directory
2. Implementation follows spec-kit templates in `.specify/templates/`
3. All code must pass pre-commit hooks before committing
4. CI pipeline must pass before merging to main branch

## Versioning

This project follows Semantic Versioning (MAJOR.MINOR.PATCH).
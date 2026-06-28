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

## Development Workflow

1. Feature specifications are written in `specs/` directory
2. Implementation follows spec-kit templates in `.specify/templates/`
3. All code must pass pre-commit hooks before committing
4. CI pipeline must pass before merging to main branch

## Versioning

This project follows Semantic Versioning (MAJOR.MINOR.PATCH).
---
title: "Resume Skill Extraction & Matching"
status: "approved"
version: "1.0"
created: "2026-01-15"
updated: "2026-06-28"
author: "Resume Analyzer Team"
---

# Spec: Resume Skill Extraction & Matching

## Overview
Enable automated extraction of technical skills from uploaded resumes and compare them against job descriptions to produce a match score and actionable improvement suggestions.

## Problem Statement
Job seekers manually compare their resumes with job descriptions, which is time-consuming and error-prone. An automated tool can quickly identify skill gaps and provide targeted suggestions for resume improvement.

## Proposed Solution
A Python-based offline analyzer that parses PDF resumes, extracts skills using a configurable skill dictionary, compares against a user-provided job description, and generates a match score with detailed feedback.

## Detailed Requirements

### Functional Requirements
1. Parse PDF and DOCX resume files to extract plain text
2. Identify technical skills, certifications, and experience keywords from extracted text
3. Accept a job description as text input (pasted or uploaded)
4. Perform fuzzy matching between resume skills and job description requirements
5. Calculate an overall match percentage score
6. Generate categorized suggestions (e.g., "Add these skills", "Improve phrasing")
7. Display results in a clean, accessible UI (Streamlit-based)
8. Support multiple resume uploads for batch comparison

### Non-Functional Requirements
1. Performance: Process a single resume in under 5 seconds
2. Security: Zero data transmission — all processing runs locally
3. Usability: Web-based UI requiring no command-line knowledge
4. Maintainability: Skill dictionary stored as a YAML/JSON config file
5. Privacy: No resume data stored after session ends

## Technical Design

### Architecture
The application follows a modular pipeline architecture:
- `app.py` — Streamlit UI entry point
- `parser.py` — PDF/DOCX text extraction
- `matcher.py` — Skill matching and scoring logic
- `output.py` — Result formatting and suggestion generation

### Components
- **Parser Module**: Uses pdfplumber for PDF, python-docx for DOCX
- **Matcher Module**: Rule-based matching with normalized skill dictionary
- **Output Module**: Formats match scores, categorized gaps, and improvement suggestions
- **UI Layer**: Streamlit interface with file upload, text input, and results display

### Data Flow
1. User uploads resume PDF/DOCX → `parser.py` extracts text
2. User pastes job description → passed to `matcher.py`
3. `matcher.py` compares extracted skills against JD requirements
4. `output.py` generates score and suggestions
5. Results displayed via Streamlit UI

## Interfaces

### API / CLI
The primary interface is a Streamlit web app. No public API exposed.
- Streamlit app runs via `streamlit run app.py`
- Configuration via `pyproject.toml` and skill dictionary file

### Configuration
- Skill dictionary: JSON/YAML file mapping skill variants to canonical names
- Match thresholds: Configured in `pyproject.toml`
- Coverage minimum: 80% enforced via pytest-cov

## Acceptance Criteria
- [x] PDF resumes are correctly parsed for text content
- [x] Skill extraction identifies 90%+ of known technical skills
- [x] Match scoring produces consistent, explainable results
- [x] Suggestions are relevant and actionable
- [x] All processing completes locally with no network calls
- [x] Test coverage exceeds 80%

## Testing Strategy
- Unit tests for each module (`test_parser.py`, `test_matcher.py`, `test_output.py`)
- Integration tests for the full pipeline
- Edge cases: empty documents, unsupported formats, special characters
- Property-based tests for matching consistency

## Dependencies
- Internal: `parser.py`, `matcher.py`, `output.py`
- External: streamlit, pdfplumber, python-docx, pytest, pytest-cov

## Related Documents
- [Plan](plan.md)
- [Tasks](tasks.md)
- [Architecture Decision Records](./adr/)

## Changelog
- 2026-01-15: Initial specification
- 2026-06-28: Updated for v1.0 compliance
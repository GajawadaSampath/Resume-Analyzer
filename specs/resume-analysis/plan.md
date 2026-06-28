---
title: "Resume Skill Extraction & Matching — Implementation Plan"
status: "approved"
version: "1.0"
created: "2026-01-15"
updated: "2026-06-28"
author: "Resume Analyzer Team"
---

# Plan: Resume Skill Extraction & Matching

## Overview
Implementation plan for building the core resume skill extraction and matching pipeline. This plan covers the development of the parser, matcher, output formatter, and Streamlit UI modules.

## Goals
1. Build a robust PDF/DOCX text extraction module
2. Develop a configurable skill matching engine
3. Create an output formatter that generates actionable suggestions
4. Implement a user-friendly Streamlit interface
5. Achieve 80%+ test coverage across all modules

## Scope

### In Scope
- PDF resume parsing via pdfplumber
- DOCX resume parsing via python-docx
- Skill dictionary-based matching (YAML/JSON config)
- Job description text input
- Match scoring (percentage-based)
- Improvement suggestions with categorized gaps
- Streamlit web UI
- Unit and integration tests

### Out of Scope
- AI/ML-based matching (rule-based only for v1)
- Database storage of resumes (session-only processing)
- Browser extensions
- Mobile app support

## Implementation Steps

### Phase 1: Foundation
- [x] Set up project structure with `pyproject.toml`
- [x] Configure development tooling (ruff, mypy, bandit)
- [x] Create skill dictionary configuration file
- [x] Implement `parser.py` for PDF and DOCX extraction

### Phase 2: Core Logic
- [x] Implement `matcher.py` with skill extraction and scoring
- [x] Implement `output.py` with suggestion generation
- [x] Build Streamlit UI in `app.py`
- [x] Create test suite (`test_matcher.py`, `test_output.py`)

### Phase 3: Quality & Automation
- [x] Set up pre-commit hooks (ruff, mypy, bandit)
- [x] Configure GitLab CI pipeline
- [x] Achieve 80%+ test coverage
- [x] Write documentation (README, CONTRIBUTING, USER_MANUAL)

## Resources

### Tools
- Python 3.10+
- Streamlit for UI
- pdfplumber for PDF parsing
- python-docx for DOCX parsing
- pytest + pytest-cov for testing
- ruff, mypy, bandit for code quality

### Dependencies
- See `pyproject.toml` for full dependency list
- Pre-commit hooks configured in `.pre-commit-config.yaml`

## Timeline
- Phase 1 (Foundation): Complete
- Phase 2 (Core Logic): Complete
- Phase 3 (Quality & Automation): Complete

## Risks and Mitigations
- **PDF parsing accuracy**: Use pdfplumber which handles most standard PDFs; add fallback for OCR if needed
- **Skill dictionary maintenance**: Keep dictionary as external config file; document contribution process
- **False positives in matching**: Use fuzzy matching thresholds; allow user override

## Success Criteria
- [x] All modules implemented and passing tests
- [x] CI pipeline green on all stages
- [x] Test coverage >= 80%
- [x] Documentation complete and accurate
- [x] User can upload resume, paste JD, and get results

## Changelog
- 2026-01-15: Initial implementation plan
- 2026-06-28: Updated for compliance requirements
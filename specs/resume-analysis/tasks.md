---
title: "Resume Skill Extraction & Matching — Tasks"
status: "approved"
version: "1.0"
created: "2026-01-15"
updated: "2026-06-28"
author: "Resume Analyzer Team"
---

# Tasks: Resume Skill Extraction & Matching

## Overview
Detailed task breakdown for implementing the resume skill extraction and matching feature. All tasks are complete for the v1.0 release.

## Prerequisites
- [x] Python 3.10+ installed
- [x] Project scaffolded with `pyproject.toml`
- [x] Development dependencies installed

## Task List

### Task 1: PDF/DOCX Parser Implementation
- **Priority:** High
- **Estimated effort:** 2 days
- **Dependencies:** None
- **Assigned to:** Backend Developer
- **Description:**
  Implement `parser.py` to extract text from PDF and DOCX files. Use pdfplumber for PDF parsing and python-docx for DOCX parsing. Handle edge cases like scanned PDFs, password-protected files, and empty documents.

  **Subtasks:**
  - [x] Implement `parse_pdf()` function with pdfplumber
  - [x] Implement `parse_docx()` function with python-docx
  - [x] Add error handling for unsupported or corrupted files
  - [x] Write unit tests for parser module

  **Definition of Done:**
  - [x] Code written and merged
  - [x] Tests passing with 80%+ coverage
  - [x] Error handling for edge cases

### Task 2: Skill Matching Engine
- **Priority:** High
- **Estimated effort:** 3 days
- **Dependencies:** Task 1
- **Assigned to:** Backend Developer
- **Description:**
  Implement `matcher.py` with a rule-based skill matching engine. Create a configurable skill dictionary and implement scoring logic that compares resume skills against job description requirements.

  **Subtasks:**
  - [x] Create skill dictionary config file
  - [x] Implement skill extraction from resume text
  - [x] Implement JD requirement parsing
  - [x] Implement match scoring algorithm
  - [x] Write unit tests for matching logic

  **Definition of Done:**
  - [x] Code written and merged
  - [x] Skill dictionary configurable via external file
  - [x] Match scoring produces consistent results
  - [x] Tests passing

### Task 3: Output Formatting & Suggestions
- **Priority:** Medium
- **Estimated effort:** 1 day
- **Dependencies:** Task 2
- **Assigned to:** Backend Developer
- **Description:**
  Implement `output.py` to format match results and generate actionable improvement suggestions. Provide categorized feedback on missing skills, weak areas, and recommended improvements.

  **Subtasks:**
  - [x] Implement score visualization formatting
  - [x] Implement categorized suggestion generation
  - [x] Add severity levels for suggestions
  - [x] Write unit tests

  **Definition of Done:**
  - [x] Suggestions include skill additions, phrasing improvements
  - [x] Output is clean and human-readable
  - [x] Tests passing

### Task 4: Streamlit UI
- **Priority:** High
- **Estimated effort:** 2 days
- **Dependencies:** Tasks 1, 2, 3
- **Assigned to:** Full-Stack Developer
- **Description:**
  Build the Streamlit user interface in `app.py` with file upload, job description input, and results display. Ensure the UI is accessible and responsive.

  **Subtasks:**
  - [x] Implement file upload widget for PDF/DOCX
  - [x] Implement text area for job description
  - [x] Build results display with score and suggestions
  - [x] Add loading states and error messages
  - [x] Test UI flow end-to-end

  **Definition of Done:**
  - [x] UI functional and tested
  - [x] All processing happens offline
  - [x] Error messages user-friendly

### Task 5: CI/CD & Quality Automation
- **Priority:** Medium
- **Estimated effort:** 1 day
- **Dependencies:** Tasks 1-4
- **Assigned to:** DevOps
- **Description:**
  Set up pre-commit hooks and GitLab CI pipeline for automated linting, type checking, security scanning, testing, and coverage enforcement.

  **Subtasks:**
  - [x] Configure pre-commit hooks (ruff, mypy, bandit)
  - [x] Configure GitLab CI pipeline stages
  - [x] Set up coverage threshold enforcement
  - [x] Add dependency auditing

  **Definition of Done:**
  - [x] Pre-commit hooks pass on all files
  - [x] CI pipeline green
  - [x] Coverage minimum 80% enforced

### Task 6: Documentation
- **Priority:** Medium
- **Estimated effort:** 1 day
- **Dependencies:** Tasks 1-4
- **Assigned to:** Technical Writer
- **Description:**
  Write comprehensive documentation including README, contributing guide, user manual, security policy, and code of conduct.

  **Subtasks:**
  - [x] Write README with setup instructions
  - [x] Write CONTRIBUTING guide
  - [x] Write USER_MANUAL
  - [x] Add SECURITY.md and CODE_OF_CONDUCT.md

  **Definition of Done:**
  - [x] All documentation files created
  - [x] Instructions verified by testing

## Acceptance Criteria
- [x] All tasks completed
- [x] All tests passing
- [x] Documentation updated
- [x] Compliance score 100%

## Notes
All tasks have been completed for the v1.0 release. Ongoing maintenance will track new feature requests and bug fixes.

## Changelog
- 2026-01-15: Initial task list
- 2026-06-28: Updated for compliance completion
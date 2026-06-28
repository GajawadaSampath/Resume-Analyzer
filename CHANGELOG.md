# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-06-28

### Added
- Initial release of Resume Analyzer
- PDF resume parsing using pdfplumber
- Skill matching algorithm with category-based organization
- Job description comparison engine
- Match score calculation (0-100%)
- ATS score calculation based on match and resume length
- Skill gap analysis with missing skills detection
- Improvement suggestions generation
- Modern Streamlit UI with:
  - Professional styling and hero section
  - Sidebar with instructions
  - File upload and job description input
  - KPI metric cards (Match Score, ATS Score, Skills Found, Missing Skills)
  - Progress visualization with color-coded indicators
  - Expandable sections for detailed analysis
  - Skill badges organized by category
- Support for languages, frameworks, and databases skill categories
- Completely offline operation - no internet required
- Documentation (README, SPEC, WORK_PLAN)
- Project issues tracking
- CI/CD pipeline configuration
- Pre-commit hooks setup
- Code quality tools (ruff, mypy, bandit, flake8, pylint, semgrep, vulture)
- Docker support
- Testing framework with pytest
- Security policy and vulnerability reporting
- Contributing guidelines
- User manual
- Code of conduct
- Editor configuration
- Environment variable template
- Spec-kit configuration for feature specifications
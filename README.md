# Resume Analyzer

**Resume Analyzer — AI-powered skill extraction and job matching tool with CI/CD, testing, and security automation.**

An offline resume analysis tool that helps students and job seekers understand how well their resume matches job descriptions and get actionable improvement suggestions.

## 📌 Problem
Students applying for jobs often don't know:
- How well their resume matches a job
- What skills are missing
- How to improve their resume

## 💡 Solution
A fully offline AI-powered Resume Analyzer that:
- Parses resumes from PDF files
- Extracts skills using a comprehensive skill dictionary
- Compares skills against job descriptions
- Calculates match score and ATS score
- Identifies skill gaps and generates improvement suggestions
- Runs completely offline — no data leaves your machine

## 🚀 Features
- **PDF Resume Parsing** — Extract text from PDF resumes using pdfplumber
- **Skill Extraction** — Comprehensive skill dictionary with 200+ skills across Languages, Frameworks, Databases, and Tools
- **Job Matching** — Compare resume skills against job description requirements
- **Match Score** — Percentage-based matching (0-100%)
- **ATS Score** — Combined score based on match and resume length
- **Skill Gap Analysis** — Identifies missing skills and generates improvement suggestions
- **Modern Streamlit UI** — Professional styling with KPI cards, progress visualization, and skill badges
- **Fully Offline** — No internet required, all processing happens locally
- **CI/CD Pipeline** — Automated linting, type checking, security scanning, and testing
- **Secret Scanning** — Gitleaks integration for detecting secrets in the repository

## 🧱 Tech Stack
- **Language**: Python 3.10+
- **UI Framework**: Streamlit
- **PDF Parsing**: pdfplumber
- **Matching**: Rule-based skill matching engine
- **Testing**: pytest with 80%+ coverage
- **Code Quality**: ruff, mypy, bandit
- **Security**: Gitleaks (secret scanning), bandit (vulnerability scanning), pip-audit (dependency audit)
- **CI/CD**: GitLab CI with lint, type_check, security, secret_scan, changelog, and test stages
- **Containerization**: Docker
- **Changelog**: Keep a Changelog + git-cliff automation

## 🏗️ Project Structure
```
resume-analyzer/
├── app.py              # Main Streamlit application
├── parser.py           # PDF parsing module
├── matcher.py          # Skill matching logic
├── output.py           # Output formatting & suggestions
├── pyproject.toml      # Project configuration
├── cliff.toml          # Changelog automation config
├── LICENSE             # AGPLv3 license
├── .gitlab-ci.yml      # CI/CD pipeline
├── .pre-commit-config.yaml  # Pre-commit hooks
├── Dockerfile          # Container support
├── specs/              # Feature specifications (Spec-Kit)
├── .specify/           # Spec-Kit configuration
│   ├── constitution.md
│   ├── templates/
│   └── memory/
└── tests/              # Test suite
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip

### Installation
```bash
# Clone the repository
git clone https://code.swecha.org/sampathg/resume-analyzer.git
cd resume-analyzer

# Install dependencies
pip install -e ".[dev]"

# Run the application
streamlit run app.py
```

## 🔒 License

This project is licensed under the **GNU Affero General Public License v3.0 (AGPLv3)**. See the [LICENSE](LICENSE) file for details.
For network server use, the AGPLv3 requires that the complete source code be made available to all users interacting with the software over a network.

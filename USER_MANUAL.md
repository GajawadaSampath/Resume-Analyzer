# Resume Analyzer — User Manual

## Overview

Resume Analyzer is an offline AI-powered tool that helps you evaluate how well your resume matches a job description. It parses your resume (PDF), extracts skills, compares them against the job description, and provides a match score with actionable suggestions.

## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
   ```bash
   git clone https://code.swecha.org/sampathg/resume-analyzer.git
   cd resume-analyzer
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Install development tools:
   ```bash
   pip install -e ".[dev]"
   ```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## How to Use

### Step 1: Upload Your Resume

1. Click the **"Browse files"** button in the upload section.
2. Select your resume in **PDF format**.
3. The file will be uploaded and processed automatically.

### Step 2: Enter Job Description

1. In the text area labeled **"Enter Job Description"**, paste the full job description text.
2. Ensure the description includes required skills, qualifications, and responsibilities.

### Step 3: Analyze

1. Click the **"Check Eligibility"** button.
2. Wait while the system analyzes your resume against the job description.

### Step 4: Review Results

The analysis dashboard shows:

| Metric | Description |
|--------|-------------|
| **Match Score** | Overall percentage match between your resume and job description |
| **ATS Score** | Applicant Tracking System compatibility score |
| **Skills Found** | Number of matching skills detected |
| **Missing Skills** | Number of required skills not found in your resume |

### Step 5: View Detailed Analysis

Expand the following sections for more details:

- **View Resume Text** — Raw extracted text from your PDF
- **Matched Skills by Category** — Skills found organized by category (Languages, Frameworks, Databases)
- **Missing Skills by Category** — Required skills you're missing, organized by category
- **Suggestions for Improvement** — Actionable recommendations to improve your resume

## Tips for Best Results

- Use a clean, text-based PDF resume (scanned images may not parse well)
- Include a comprehensive job description with specific skill requirements
- Ensure your resume includes relevant keywords from the job description
- Keep your resume between 200–500 words for optimal ATS scoring

## Troubleshooting

| Issue | Solution |
|-------|----------|
| PDF not parsing | Ensure the PDF is text-based, not a scanned image |
| Low match score | Add more relevant keywords and skills from the job description |
| App not starting | Verify Python 3.10+ is installed and all dependencies are installed |
| Upload fails | Check file is valid PDF and under size limit |

## Support

For issues and feature requests, please open an issue on the GitLab repository.
---
title: "Resume Skill Extraction and Matching"
status: "implemented"
version: "1.0"
created: "2026-06-28"
updated: "2026-06-28"
author: "Resume Analyzer Team"
---

# Feature: Resume Skill Extraction and Matching

## Description
Extract skills from parsed resume text and match them against a predefined skill dictionary, categorizing results by skill type (languages, frameworks, databases, tools).

## Motivation
Users need to understand which skills from their resume are recognized by the system and how they map to job market categories. This enables accurate skill gap analysis and job matching.

## Requirements

### Functional Requirements
1. Extract skills from resume text using a comprehensive skill dictionary
2. Categorize matched skills into: Languages, Frameworks, Databases, Tools
3. Calculate match score between resume skills and job description requirements
4. Identify missing skills that are in the job description but not in the resume
5. Generate improvement suggestions based on missing skills
6. Calculate ATS score based on match percentage and resume length

### Non-Functional Requirements
1. Performance: Matching should complete in under 2 seconds
2. Accuracy: Maintain comprehensive skill dictionary with 200+ skills
3. Usability: Results should be clearly categorized and visually presented

## Technical Design

### Components
- `matcher.py`: Core matching module with `extract_skills()`, `calculate_match_score()`, `calculate_ats_score()`, `get_missing_skills()`, `get_improvement_suggestions()` functions
- `output.py`: Output formatting module with `format_results()`, `display_results()` functions
- Skill dictionary: Comprehensive mapping of skills to categories

### Data Flow
1. Parsed resume text is passed to `extract_skills()`
2. Skills are matched against the dictionary and categorized
3. Job description skills are extracted similarly
4. Match score is calculated as percentage of JD skills found in resume
5. ATS score combines match score with resume length factor
6. Missing skills are identified and improvement suggestions generated
7. Results are formatted and displayed in the Streamlit UI

## Acceptance Criteria
- [x] Skills are correctly extracted and categorized from resume text
- [x] Match score accurately reflects JD-to-resume skill overlap
- [x] ATS score calculation is consistent and documented
- [x] Missing skills are correctly identified
- [x] Improvement suggestions are relevant and actionable
- [x] Results display is clear and well-organized

## Testing Strategy
- Unit tests for each matching function
- Edge cases: empty text, no matching skills, all skills matching
- Integration tests with sample resumes and job descriptions

## Related Issues
- Issue #3: Skill Matching Module
- Issue #4: Output Formatting and Suggestions

## Changelog
- 2026-06-28: Initial specification
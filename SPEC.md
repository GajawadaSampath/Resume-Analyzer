# 📋 Specification Document

## 🎯 Objective
Build an offline AI system that analyzes resumes against job descriptions.

---

## 🧩 Functional Requirements

1. Upload resume (PDF)
2. Extract text from resume
3. Input job description
4. Analyze using local LLM
5. Return:
   - Match score (0–100)
   - Skills found
   - Missing skills
   - Recommendations

---

## ⚙️ Non-Functional Requirements

- Must run offline
- Response time < 30 seconds
- Works on CPU (no GPU required)
- Simple API interface

---

## 📡 API Design

### POST /analyze

**Input:**
- file (PDF)
- job_desc (string)

**Output:**
```json
{
  "match_score": 75,
  "skills_found": [],
  "missing_skills": [],
  "recommendations": []
}
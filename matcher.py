import re

SKILLS_DICTIONARY = {
    "languages": ["python", "java", "c++", "javascript", "typescript", "go", "rust", "c#", "php"],
    "frameworks": ["fastapi", "fast api", "fast-api", "django", "flask", "express", "react", "angular", "vue"],
    "databases": ["sql", "mysql", "postgresql", "postgres", "mongodb", "redis", "oracle", "sqlite"]
}

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    return text

def extract_skills(text):
    text = preprocess_text(text)
    found = {}
    for category, skills in SKILLS_DICTIONARY.items():
        found[category] = []
        for skill in skills:
            skill_clean = re.sub(r"\s+", "", skill)
            if skill_clean in text.replace(" ", "") and skill_clean not in found[category]:
                found[category].append(skill_clean)
    return found

def match_skills(resume_text, job_desc):
    resume_text = clean_text(resume_text)
    job_desc = clean_text(job_desc)

    resume_words = set(resume_text.split())
    job_words = set(job_desc.split())

    if not job_words:
        return 0, []

    matched = resume_words.intersection(job_words)
    score = (len(matched) / len(job_words)) * 100

    return round(score, 2), sorted(list(matched))

def calculate_match_score(resume_text, job_desc):
    job_words = set(preprocess_text(job_desc).split())
    resume_skills = extract_skills(resume_text)
    
    resume_text_clean = preprocess_text(resume_text).replace(" ", "")
    
    matched_all = []
    for category, skills in resume_skills.items():
        matched_all.extend(skills)
    
    matched_in_job = []
    for skill in matched_all:
        for jw in job_words:
            if jw.replace(" ", "") in skill or skill in jw.replace(" ", ""):
                matched_in_job.append(skill)
                break
    
    if not job_words:
        return 0, []
    
    job_skill_matches = set()
    for jw in job_words:
        for category, skills in SKILLS_DICTIONARY.items():
            for skill in skills:
                skill_clean = re.sub(r"\s+", "", skill)
                if jw.replace(" ", "") == skill_clean or skill_clean in jw.replace(" ", ""):
                    job_skill_matches.add(skill_clean)
                    break
    
    matched_in_job = set()
    for skill in set(matched_all):
        for jsm in job_skill_matches:
            if skill == jsm or skill in jsm or jsm in skill:
                matched_in_job.add(skill)
    
    score = (len(matched_in_job) / len(job_skill_matches) * 100) if job_skill_matches else 0
    return round(score, 2), sorted(list(matched_in_job))

def find_missing_skills(resume_text, job_desc):
    job_words = set(preprocess_text(job_desc).split())
    job_skills = set()
    
    for jw in job_words:
        for category, skills in SKILLS_DICTIONARY.items():
            for skill in skills:
                skill_clean = re.sub(r"\s+", "", skill)
                jw_clean = re.sub(r"\s+", "", jw)
                if jw_clean == skill_clean or skill_clean == jw_clean.replace("-", "").replace("_", ""):
                    job_skills.add(skill_clean)
                    break
    
    resume_skills = extract_skills(resume_text)
    resume_all = set()
    for skills in resume_skills.values():
        resume_all.update(skills)
    
    missing = job_skills - resume_all
    missing_by_category = {}
    for ms in missing:
        for category, skills in SKILLS_DICTIONARY.items():
            for skill in skills:
                skill_clean = re.sub(r"\s+", "", skill)
                if skill_clean == ms:
                    if category not in missing_by_category:
                        missing_by_category[category] = []
                    if skill_clean not in missing_by_category[category]:
                        missing_by_category[category].append(skill_clean)
                    break
    
    return missing, missing_by_category

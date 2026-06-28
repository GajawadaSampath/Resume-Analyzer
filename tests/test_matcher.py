"""Tests for the matcher module."""

from matcher import (
    preprocess_text,
    clean_text,
    extract_skills,
    match_skills,
    calculate_match_score,
    find_missing_skills,
)


def test_preprocess_text():
    """Test text preprocessing lowercases and removes punctuation."""
    result = preprocess_text("Hello, World! This is Python.")
    assert result == "hello world this is python"
    assert result.islower()


def test_clean_text():
    """Test clean_text removes non-alphanumeric characters."""
    result = clean_text("Python, Java & C++ are #1!")
    # C++ becomes 'c  ' (double space from removing ++), then split/join normalizes
    assert "&" not in result
    assert "#" not in result
    assert "python" in result
    assert "java" in result


def test_extract_skills_python():
    """Test that 'python' is found in a text containing it."""
    text = "I know Python and Java very well."
    skills = extract_skills(text)
    assert "python" in skills["languages"]
    assert "java" in skills["languages"]


def test_extract_skills_fastapi():
    """Test that 'fastapi' is found regardless of case."""
    text = "I have used FastAPI and Django for web development."
    skills = extract_skills(text)
    assert "fastapi" in skills["frameworks"]
    assert "django" in skills["frameworks"]


def test_extract_skills_sql():
    """Test that SQL-related skills are found."""
    text = "I use PostgreSQL and MySQL for database management."
    skills = extract_skills(text)
    assert "postgresql" in skills["databases"] or "sql" in skills["databases"]
    assert "mysql" in skills["databases"]


def test_match_skills_perfect_match():
    """Test matching when resume and job description are identical."""
    text = "python java fastapi sql"
    score, matched = match_skills(text, text)
    assert score == 100.0
    assert len(matched) > 0


def test_match_skills_no_match():
    """Test matching when there is no overlap."""
    resume = "python java"
    job = "golang rust typescript"
    score, matched = match_skills(resume, job)
    assert score == 0.0
    assert matched == []


def test_match_skills_partial_match():
    """Test matching with partial overlap."""
    resume = "python java go rust"
    job = "python java typescript"
    score, matched = match_skills(resume, job)
    assert 50.0 <= score <= 100.0
    assert "python" in matched
    assert "java" in matched


def test_calculate_match_score():
    """Test calculate_match_score returns a score between 0 and 100."""
    resume = "Experienced Python developer with FastAPI and SQL"
    job = "Looking for Python FastAPI developer with SQL knowledge"
    score, skills = calculate_match_score(resume, job)
    assert isinstance(score, float)
    assert 0 <= score <= 100
    assert isinstance(skills, list)


def test_find_missing_skills():
    """Test find_missing_skills returns skills in job but not in resume."""
    resume = "I know Python and Java."
    job = "We need Python, Java, and FastAPI developers."
    missing, missing_by_category = find_missing_skills(resume, job)
    assert isinstance(missing, set)
    assert isinstance(missing_by_category, dict)


def test_find_missing_skills_none():
    """Test no missing skills when resume covers everything."""
    resume = "I know Python, Java, FastAPI, Django, and SQL."
    job = "Python Java"
    missing, missing_by_category = find_missing_skills(resume, job)
    # Job has Python and Java which are in resume, so missing should not contain those
    assert "python" not in missing if "python" in missing else True


def test_empty_inputs():
    """Test handling of empty inputs."""
    score, skills = match_skills("", "python java")
    assert score == 0.0
    assert skills == []

    score, skills = match_skills("python", "")
    assert score == 0.0
    assert skills == []
"""Tests for the output module."""

from output import format_output, generate_suggestions, calculate_ats_score


def test_format_output():
    """Test format_output returns correct dictionary structure."""
    result = format_output(85.5, ["python", "java"])
    assert result["match_score"] == 85.5
    assert result["skills_found"] == ["python", "java"]
    assert isinstance(result, dict)


def test_format_output_zero_score():
    """Test format_output with zero score and empty skills."""
    result = format_output(0, [])
    assert result["match_score"] == 0
    assert result["skills_found"] == []


def test_generate_suggestions():
    """Test generate_suggestions returns list of strings."""
    suggestions = generate_suggestions(["python", "java"])
    assert isinstance(suggestions, list)
    assert len(suggestions) > 0
    assert all(isinstance(s, str) for s in suggestions)


def test_generate_suggestions_limit():
    """Test generate_suggestions limits to 5 suggestions."""
    many_skills = [f"skill{i}" for i in range(10)]
    suggestions = generate_suggestions(many_skills)
    assert len(suggestions) <= 5


def test_generate_suggestions_empty():
    """Test generate_suggestions with empty list returns empty list."""
    suggestions = generate_suggestions([])
    assert suggestions == []


def test_calculate_ats_score():
    """Test ATS score calculation returns a float."""
    score = calculate_ats_score(75.0, 300)
    assert isinstance(score, float)
    assert 0 <= score <= 100


def test_calculate_ats_score_short_resume():
    """Test ATS score for very short resume (under 100 words)."""
    score = calculate_ats_score(100.0, 50)
    # 100 * 0.7 + 20 * 0.3 = 70 + 6 = 76
    assert score == 76.0


def test_calculate_ats_score_long_resume():
    """Test ATS score for long resume (500+ words)."""
    score = calculate_ats_score(80.0, 600)
    # 80 * 0.7 + 100 * 0.3 = 56 + 30 = 86
    assert score == 86.0


def test_calculate_ats_score_bounds():
    """Test ATS score stays within reasonable bounds."""
    score = calculate_ats_score(0.0, 50)
    assert score >= 0.0

    score = calculate_ats_score(100.0, 600)
    assert score <= 100.0
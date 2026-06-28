def format_output(score, skills):
    return {
        "match_score": score,
        "skills_found": skills
    }

def generate_suggestions(missing_skills):
    suggestions = []
    for skill in missing_skills:
        suggestions.append(f"Add {skill} project experience")
        suggestions.append(f"Learn {skill} to improve your resume")
    return suggestions[:5]

def calculate_ats_score(match_score, resume_word_count):
    if resume_word_count < 100:
        length_score = 20
    elif resume_word_count < 200:
        length_score = 40
    elif resume_word_count < 300:
        length_score = 60
    elif resume_word_count < 500:
        length_score = 80
    else:
        length_score = 100
    return round((match_score * 0.7) + (length_score * 0.3), 2)
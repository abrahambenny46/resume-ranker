def explain_matches(jd_text, resume_text):
    jd_keywords = set(jd_text.lower().split())
    resume_words = resume_text.lower().split()
    matched = [word for word in resume_words if word in jd_keywords]
    return list(set(matched))[:100]  # Top 100 matched words

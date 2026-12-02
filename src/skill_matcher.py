def match_skills(resume_skills, job_skills):
    matched_skills = []
    missing_skills = []

    for skill in job_skills:
        if skill.lower() in [s.lower() for s in resume_skills]:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if len(job_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = (len(matched_skills) / len(job_skills)) * 100

    return matched_skills, missing_skills, match_percentage


if __name__ == "__main__":
    resume_skills = ["Python", "SQL", "Java"]
    job_skills = ["Python", "SQL", "Machine Learning", "Pandas"]

    matched, missing, percentage = match_skills(resume_skills, job_skills)

    print("Matched Skills:", matched)
    print("Missing Skills:", missing)
    print("Match Percentage:", percentage, "%")
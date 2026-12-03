def analyze_skill_gap(resume_skills, job_skills):
    missing_skills = []

    resume_skills_lower = [skill.lower() for skill in resume_skills]

    for skill in job_skills:
        if skill.lower() not in resume_skills_lower:
            missing_skills.append(skill)

    return missing_skills


if __name__ == "__main__":
    resume_skills = ["Python", "SQL", "Java"]
    job_skills = ["Python", "SQL", "Machine Learning", "Pandas"]

    missing = analyze_skill_gap(resume_skills, job_skills)

    print("Missing Skills:", missing)
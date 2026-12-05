def simulate_career_path(current_skills, target_role):

    career_requirements = {
        "AI Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "NLP"
        ],
        "Data Scientist": [
            "Python",
            "SQL",
            "Statistics",
            "Machine Learning"
        ],
        "Data Analyst": [
            "Python",
            "SQL",
            "Excel",
            "Power BI"
        ]
    }

    if target_role not in career_requirements:
        return None, None

    required_skills = career_requirements[target_role]

    current_lower = [skill.lower() for skill in current_skills]

    matched = []
    missing = []

    for skill in required_skills:
        if skill.lower() in current_lower:
            matched.append(skill)
        else:
            missing.append(skill)

    return matched, missing


if __name__ == "__main__":

    current_skills = ["Python", "SQL", "Java"]

    target_role = "AI Engineer"

    matched, missing = simulate_career_path(
        current_skills, target_role
    )

    print("Target Career:", target_role)
    print("Already Have:", matched)
    print("Skills to Learn:", missing)
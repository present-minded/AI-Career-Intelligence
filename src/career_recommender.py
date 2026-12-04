def recommend_career(skills):
    skills = [skill.lower() for skill in skills]

    recommendations = []

    if "python" in skills and "machine learning" in skills:
        recommendations.append("Machine Learning Engineer")

    if "python" in skills and "sql" in skills and "data science" in skills:
        recommendations.append("Data Scientist")

    if "python" in skills and "sql" in skills:
        recommendations.append("Data Analyst")

    if "python" in skills and "java" in skills:
        recommendations.append("Software Developer")

    if not recommendations:
        recommendations.append("More skills needed for career recommendation")

    return recommendations


if __name__ == "__main__":
    candidate_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Data Science"
    ]

    careers = recommend_career(candidate_skills)

    print("Candidate Skills:", candidate_skills)
    print("\nRecommended Career Roles:")

    for career in careers:
        print("-", career)
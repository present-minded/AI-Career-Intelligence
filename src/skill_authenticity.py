def check_skill_level(score):

    if score >= 80:
        return "Strong"
    elif score >= 60:
        return "Average"
    else:
        return "Needs Improvement"


def skill_assessment(skills):

    total = 0
    weak_skills = []

    print("\nCandidate Skill Report")
    print("----------------------")

    for skill in skills:

        score = skills[skill]
        level = check_skill_level(score)

        print(skill, ":", score, "% -", level)

        total = total + score

        if score < 60:
            weak_skills.append(skill)

    average = total / len(skills)

    print("\nOverall Skill Score:", round(average, 2), "%")

    print("Skills to Improve:", weak_skills)

    if average >= 80:
        print("Overall Result: Excellent")
    elif average >= 60:
        print("Overall Result: Good")
    else:
        print("Overall Result: Needs Improvement")


if __name__ == "__main__":

    candidate_skills = {
        "Python": 85,
        "Machine Learning": 65,
        "SQL": 45,
        "Data Science": 75,
        "Java": 80
    }

    skill_assessment(candidate_skills)
def check_readiness(score):

    if score >= 80:
        return "Placement Ready"

    elif score >= 60:
        return "Almost Ready"

    else:
        return "Needs More Preparation"


def analyze_placement_readiness(skills):

    total_score = 0
    weak_skills = []

    print("\nPlacement Readiness Report")
    print("--------------------------")

    for skill, score in skills.items():

        total_score = total_score + score

        if score < 60:
            weak_skills.append(skill)

        print(skill, ":", score, "%")

    average_score = total_score / len(skills)

    readiness = check_readiness(average_score)

    print("\nOverall Readiness:", round(average_score, 2), "%")
    print("Placement Status:", readiness)

    print("\nSkills to Improve:")

    if len(weak_skills) == 0:
        print("All skills are performing well!")

    else:
        for skill in weak_skills:
            print("-", skill)

    print("\nFinal Suggestion:")

    if average_score >= 80:
        print("Start applying for internships and placements.")

    elif average_score >= 60:
        print("Improve your weak skills and practice projects.")

    else:
        print("Focus on programming, DSA and technical fundamentals.")


if __name__ == "__main__":

    candidate_skills = {
        "Python": 85,
        "Machine Learning": 65,
        "DSA": 55,
        "SQL": 75,
        "Communication": 50
    }

    analyze_placement_readiness(candidate_skills)
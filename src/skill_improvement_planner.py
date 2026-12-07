def make_learning_plan(skills):

    learning_plan = []

    for skill, score in skills.items():

        if score < 60:

            if skill == "Python":
                learning_plan.append("Practice Python basics and programs with exercises")

            elif skill == "SQL":
                learning_plan.append("Learn SQL queries and joins with practice exercises")

            elif skill == "Machine Learning":
                learning_plan.append("Study ML algorithms and practice models and datasets")

            elif skill == "Data Science":
                learning_plan.append("Practice NumPy, Pandas and data analysis with real-world projects")

            elif skill == "Java":
                learning_plan.append("Practice Java programming and OOP concepts with exercises")

            else:
                learning_plan.append("Improve " + skill + " with regular practice and Learning resources")

    return learning_plan


def show_improvement_report(skills):

    print("\nSkill Improvement Report")
    print("------------------------")

    weak_skills = []

    for skill, score in skills.items():

        if score < 60:
            weak_skills.append(skill)

    if len(weak_skills) == 0:
        print("No weak skills found. Keep learning!")

    else:
        print("Skills to Improve:", weak_skills)

        plan = make_learning_plan(skills)

        print("\nYour Learning Plan:")

        for task in plan:
            print("-", task)


if __name__ == "__main__":

    candidate_skills = {
        "Python": 85,
        "SQL": 55,
        "Machine Learning": 55,
        "Data Science": 70,
        "Java": 50
    }

    show_improvement_report(candidate_skills)
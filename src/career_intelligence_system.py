import pandas as pd
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("data/placement_dataset.csv")


def career_intelligence_system(data):

    X = data[["python_score", "ml_score",
              "dsa_score", "sql_score",
              "projects", "internship"]]

    y = data["placement_status"]

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    skills = {
        "Python": 85,
        "Machine Learning": 75,
        "DSA": 55,
        "SQL": 60
    }

    projects = 2
    internship = 0

    print("AI Career Intelligence Report")
    print("-----------------------------")

    average = sum(skills.values()) / len(skills)

    print("\nAverage Skill Score:", average)

    if skills["Python"] >= 70 and skills["Machine Learning"] >= 70:
        career = "AI/ML Engineer"

    elif skills["Python"] >= 70 and skills["SQL"] >= 70:
        career = "Data Analyst"

    else:
        career = "Software Developer"

    print("Recommended Career:", career)

    candidate = pd.DataFrame(
        [[skills["Python"],
          skills["Machine Learning"],
          skills["DSA"],
          skills["SQL"],
          projects, internship]],
        columns=X.columns
    )

    prediction = model.predict(candidate)[0]

    index = list(model.classes_).index("Placed")

    chance = model.predict_proba(candidate)[0][index] * 100

    print("Placement Prediction:", prediction)
    print("Placement Probability:", round(chance, 2), "%")

    print("\nImprovement Suggestions:")

    for skill, score in skills.items():

        if score < 70:
            print("Improve", skill)

    if projects < 3:
        print("Build more projects")

    if internship == 0:
        print("Apply for internships")


career_intelligence_system(data)
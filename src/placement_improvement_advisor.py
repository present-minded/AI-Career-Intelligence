import pandas as pd

def placement_improvement_advisor(data):

    from sklearn.linear_model import LogisticRegression

    X = data[["python_score", "ml_score", "dsa_score",
              "sql_score", "projects", "internship"]]

    y = data["placement_status"]

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    candidate = pd.DataFrame(
        [[65, 45, 50, 80, 1, 0]],
        columns=X.columns
    )

    index = list(model.classes_).index("Placed")

    before = model.predict_proba(candidate)[0][index] * 100

    improved = candidate.copy()

    print("Placement Improvement Report")
    print("----------------------------")

    for skill in ["python_score", "ml_score",
                  "dsa_score", "sql_score"]:

        if candidate.loc[0, skill] < 70:
            print("Improve:", skill)
            improved.loc[0, skill] = 75

    if candidate.loc[0, "projects"] < 3:
        print("Work on more projects")
        improved.loc[0, "projects"] = 3

    after = model.predict_proba(improved)[0][index] * 100

    print("\nCurrent Prediction:",
          model.predict(candidate)[0])

    print("Before Improvement:", round(before, 2), "%")

    print("After Improvement:", round(after, 2), "%")

    print("Improvement:", round(after - before, 2),
          "percentage points")


data = pd.read_csv("data/placement_dataset.csv")
placement_improvement_advisor(data)
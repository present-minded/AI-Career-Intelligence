import pandas as pd
data = pd.read_csv("data/placement_dataset.csv")
def placement_scenario_simulator(data):

    from sklearn.linear_model import LogisticRegression

    X = data[["python_score", "ml_score",
              "dsa_score", "sql_score",
              "projects", "internship"]]

    y = data["placement_status"]

    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)

    scenarios = {
        "Current Skills": [65, 45, 50, 80, 1, 0],

        "Improve DSA": [65, 45, 80, 80, 1, 0],

        "Improve ML": [65, 80, 50, 80, 1, 0],

        "More Projects": [65, 45, 50, 80, 4, 0],

        "Complete Internship": [65, 45, 50, 80, 1, 1],

        "Improve All Skills": [85, 85, 85, 85, 4, 1]
    }

    index = list(model.classes_).index("Placed")

    results = {}

    print("Placement Scenario Report")
    print("-------------------------")

    for name, scores in scenarios.items():

        candidate = pd.DataFrame(
            [scores], columns=X.columns
        )

        prediction = model.predict(candidate)[0]

        chance = model.predict_proba(candidate)[0][index] * 100

        results[name] = chance

        print("\nScenario:", name)
        print("Prediction:", prediction)
        print("Placement Probability:", round(chance, 2), "%")

    best = max(results, key=results.get)

    print("\nBest Scenario:", best)
    print("Highest Probability:", round(results[best], 2), "%")


placement_scenario_simulator(data)
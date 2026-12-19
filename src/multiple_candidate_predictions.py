import pandas as pd

def predict_multiple_candidates(data):

    from sklearn.linear_model import LogisticRegression

    X = data[
        [
            "python_score",
            "ml_score",
            "dsa_score",
            "sql_score",
            "projects",
            "internship"
        ]
    ]

    y = data["placement_status"]

    model = LogisticRegression(max_iter=1000)

    model.fit(X, y)

    candidates = pd.DataFrame(
        [
            [85, 80, 75, 80, 3, 1],
            [45, 50, 40, 55, 1, 0],
            [75, 70, 65, 80, 2, 1],
            [60, 55, 50, 65, 1, 0]
        ],
        columns=X.columns
    )

    predictions = model.predict(candidates)

    probabilities = model.predict_proba(candidates)

    placed_index = list(model.classes_).index("Placed")

    print("Multiple Candidate Placement Report")
    print("-----------------------------------")

    for i in range(len(candidates)):

        chance = probabilities[i][placed_index] * 100

        print("\nCandidate:", i + 1)

        print("Placement Prediction:", predictions[i])

        print("Placement Probability:", round(chance, 2), "%")


data = pd.read_csv("data/placement_dataset.csv")

predict_multiple_candidates(data)

import pandas as pd
def train_placement_model(data):

    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score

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

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = LogisticRegression(max_iter=1000)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("Placement Prediction Report")
    print("---------------------------")

    print("Training Candidates:", len(X_train))
    print("Testing Candidates:", len(X_test))

    print("\nPredicted Results:")
    print(list(predictions))

    print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

    new_candidate = pd.DataFrame(
        [[85, 80, 75, 80, 3, 1]],
        columns=X.columns
    )

    result = model.predict(new_candidate)

    print("\nNew Candidate Prediction:", result[0])


data = pd.read_csv("data/placement_dataset.csv")

train_placement_model(data)

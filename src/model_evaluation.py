import pandas as pd

def evaluate_placement_model(data):

    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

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

    matrix = confusion_matrix(
        y_test, predictions,
        labels=["Not Placed", "Placed"]
    )

    print("Model Evaluation Report")
    print("-----------------------")

    print("Model Accuracy:", round(accuracy * 100, 2), "%")

    print("\nConfusion Matrix:")
    print(matrix)

    print("\nClassification Report:")
    print(classification_report(
        y_test, predictions, zero_division=0
    ))

    print("\nActual Results:", list(y_test))
    print("Predicted Results:", list(predictions))


data = pd.read_csv("data/placement_dataset.csv")

evaluate_placement_model(data)
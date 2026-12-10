import pandas as pd
import numpy as np


def analyze_placement_data(file_path):

    data = pd.read_csv(file_path)

    print("\nPlacement Dataset Analysis")
    print("--------------------------")

    print("\nTotal Candidates:", len(data))

    print("\nDataset Information:")
    print(data.info())

    print("\nFirst 5 Candidates:")
    print(data.head())

    print("\nMissing Values:")
    print(data.isnull().sum())

    skill_columns = [
        "python_score",
        "ml_score",
        "dsa_score",
        "sql_score"
    ]

    print("\nAverage Skill Scores:")

    for skill in skill_columns:

        average = np.mean(data[skill])

        print(skill, ":", round(average, 2))

    print("\nPlacement Status Count:")
    print(data["placement_status"].value_counts())

    print("\nAverage Scores by Placement Status:")
    print(
        data.groupby("placement_status")[skill_columns].mean().round(2)
    )


if __name__ == "__main__":

    file_path = "data/placement_dataset.csv"

    analyze_placement_data(file_path)
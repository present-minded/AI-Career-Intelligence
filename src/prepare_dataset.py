import csv


def load_placement_data(file_path):

    candidates = []

    with open(file_path, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:
            candidates.append(row)

    return candidates


if __name__ == "__main__":

    file_path = "data/placement_dataset.csv"

    candidates = load_placement_data(file_path)

    print("Placement Dataset")
    print("-----------------")

    print("Total Candidates:", len(candidates))

    print("\nCandidate Details:")

    for candidate in candidates:

        print(
            candidate["candidate_id"],
            candidate["python_score"],
            candidate["ml_score"],
            candidate["dsa_score"],
            candidate["placement_status"]
        )
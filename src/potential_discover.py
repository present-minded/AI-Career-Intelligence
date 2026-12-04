def discover_potential(scores):
    total_score = sum(scores.values())
    potential_score = total_score / len(scores)

    if potential_score >= 80:
        level = "High Potential"
    elif potential_score >= 60:
        level = "Good Potential"
    else:
        level = "Needs Improvement"

    return potential_score, level


if __name__ == "__main__":
    assessment_scores = {
        "Problem Solving": 50,
        "Programming Logic": 70,
        "Analytical Thinking": 75,
    }

    score, level = discover_potential(assessment_scores)

    print("Assessment Scores:", assessment_scores)
    print("Overall Potential Score:", score)
    print("Potential Level:", level)
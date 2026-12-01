from pydoc import text


def clean_resume_text(text):
    text = " ".join(text.split())
    return text


if __name__ == "__main__":
    sample_text = """
    Python     Machine Learning
    Data Science       SQL
    """

    cleaned_text = clean_resume_text(sample_text)

    print("Original Resume Text:")
    print(sample_text)

    print("\nCleaned Resume Text:")
    print(cleaned_text)
    def extract_skills(text):
        skills = [
            "Python",
            "C++",
            "Java",
            "Machine Learning",
            "Data Science",
            "SQL",
        ]

        Found_skills =[]
        for skill in skills:
            if skill.lower() in text.lower():
                Found_skills.append(skill)
        return Found_skills

    found_skills = extract_skills(cleaned_text)
print("\nExtracted Skills:")
print(found_skills)
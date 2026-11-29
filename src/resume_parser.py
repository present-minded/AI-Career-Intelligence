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
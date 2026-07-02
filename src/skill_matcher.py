import re

# Skills list (you can add more later)
SKILLS = [
    "python",
    "java",
    "sql",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data analysis",
    "data science",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "keras",
    "excel",
    "power bi",
    "tableau",
    "git",
    "github",
    "aws",
    "azure",
    "docker",
    "flask",
    "django",
    "communication",
    "leadership",
    "problem solving",
    "statistics",
    "nlp"
]


def extract_skills(text):
    """
    Extract skills from resume text.
    """

    if not isinstance(text, str):
        return []

    text = text.lower()

    found = []

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            found.append(skill)

    return sorted(list(set(found)))
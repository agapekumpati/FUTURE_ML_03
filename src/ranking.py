import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_required_skills(job_description):
    """
    Extract required skills from the job description.
    """
    skills = []

    for line in job_description.split("\n"):
        line = line.strip().lower()

        if line == "":
            continue

        if "job title" in line:
            continue

        if "required skills" in line:
            continue

        skills.append(line)

    return skills


def rank_candidates(df, job_description):

    # Extract required skills
    required_skills = extract_required_skills(job_description)

    # TF-IDF
    vectorizer = TfidfVectorizer()

    documents = [job_description] + df["Cleaned_Resume"].tolist()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    ).flatten()

    final_scores = []
    matched_skills_list = []
    missing_skills_list = []

    for i, row in df.iterrows():

        resume_skills = row["Extracted_Skills"]

        matched = [
            skill
            for skill in required_skills
            if skill in resume_skills
        ]

        missing = [
            skill
            for skill in required_skills
            if skill not in resume_skills
        ]

        skill_score = len(matched) / len(required_skills)

        similarity = similarity_scores[i]

        final_score = (0.7 * similarity + 0.3 * skill_score) * 100

        final_scores.append(round(final_score, 2))
        matched_skills_list.append(", ".join(matched))
        missing_skills_list.append(", ".join(missing))

    df["Similarity"] = (similarity_scores * 100).round(2)
    df["Matched Skills"] = matched_skills_list
    df["Missing Skills"] = missing_skills_list
    df["Final Score"] = final_scores

    df = df.sort_values(
        by="Final Score",
        ascending=False
    )

    df.reset_index(drop=True, inplace=True)

    df["Rank"] = df.index + 1

    return df
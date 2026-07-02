import matplotlib.pyplot as plt
from collections import Counter


def plot_top_candidates(df):

    top10 = df.head(10)

    plt.figure(figsize=(10, 6))

    plt.bar(
        top10["Rank"].astype(str),
        top10["Final Score"]
    )

    plt.title("Top 10 Ranked Candidates")
    plt.xlabel("Candidate Rank")
    plt.ylabel("Final Score")

    plt.tight_layout()

    plt.savefig("outputs/top_candidates.png")

    plt.close()


def plot_similarity(df):

    plt.figure(figsize=(10, 6))

    plt.hist(df["Similarity"], bins=20)

    plt.title("Resume Similarity Distribution")
    plt.xlabel("Similarity Score")
    plt.ylabel("Number of Candidates")

    plt.tight_layout()

    plt.savefig("outputs/similarity_distribution.png")

    plt.close()


def plot_skill_frequency(df):

    all_skills = []

    for skills in df["Extracted_Skills"]:
        all_skills.extend(skills)

    counter = Counter(all_skills)

    skills = list(counter.keys())
    values = list(counter.values())

    plt.figure(figsize=(12, 6))

    plt.bar(skills, values)

    plt.xticks(rotation=90)

    plt.title("Most Common Skills")

    plt.tight_layout()

    plt.savefig("outputs/skill_frequency.png")

    plt.close()
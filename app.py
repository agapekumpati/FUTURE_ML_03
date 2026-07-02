from src.data_loader import load_resume_data, load_job_description
from src.preprocess import clean_text
from src.skill_matcher import extract_skills
from src.ranking import rank_candidates
from src.utils import (
    plot_top_candidates,
    plot_similarity,
    plot_skill_frequency,
)


def main():

    print("=" * 80)
    print("        AI Resume Screening & Candidate Ranking System")
    print("=" * 80)

    # Load Data
    resume_df = load_resume_data()
    job_description = load_job_description()

    print("\n✅ Resume Dataset Loaded Successfully!")

    # Clean Resume Text
    resume_df["Cleaned_Resume"] = resume_df["Resume_str"].apply(clean_text)

    # Extract Skills
    resume_df["Extracted_Skills"] = resume_df["Cleaned_Resume"].apply(extract_skills)

    print("✅ Resume Preprocessing Completed!")

    # Rank Candidates
    ranked_df = rank_candidates(resume_df, job_description)

    # Save CSV
    ranked_df.to_csv("outputs/ranked_candidates.csv", index=False)

    # Generate Graphs
    plot_top_candidates(ranked_df)
    plot_similarity(ranked_df)
    plot_skill_frequency(ranked_df)

    print("\n📁 Files Generated Successfully")
    print("- ranked_candidates.csv")
    print("- top_candidates.png")
    print("- similarity_distribution.png")
    print("- skill_frequency.png")

    print("\n" + "=" * 80)
    print("TOP 10 CANDIDATES")
    print("=" * 80)

    columns = [
        "Rank",
        "Category",
        "Similarity",
        "Final Score",
        "Matched Skills",
        "Missing Skills",
    ]

    print(ranked_df[columns].head(10).to_string(index=False))


if __name__ == "__main__":
    main()
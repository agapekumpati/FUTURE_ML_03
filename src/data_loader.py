import os
import pandas as pd


def load_resume_data(file_path=None):
    """
    Load the resume dataset automatically.
    """

    # If a path is provided, use it
    if file_path is not None:
        return pd.read_csv(file_path)

    # Otherwise search inside data folder
    data_folder = "data"

    for root, dirs, files in os.walk(data_folder):
        for file in files:
            if file.lower() == "resume.csv":
                full_path = os.path.join(root, file)
                print(f"Resume dataset found: {full_path}")
                return pd.read_csv(full_path)

    raise FileNotFoundError("Resume.csv not found inside the data folder.")


def load_job_description(file_path="data/job_description.txt"):
    """
    Load the job description.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Job description not found at {file_path}"
        )

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()
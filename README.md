# 💼 SmartHire AI – Resume Screening & Candidate Ranking System

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?style=for-the-badge&logo=scikitlearn)
![NLP](https://img.shields.io/badge/NLP-Resume%20Screening-green?style=for-the-badge)

## 📌 Project Overview

SmartHire AI is an AI-powered Resume Screening & Candidate Ranking System developed as part of **Future Interns – Machine Learning Task 3 (2026)**.

The application automatically analyzes resumes, extracts relevant skills using Natural Language Processing (NLP), compares them with a job description, calculates similarity scores, identifies missing skills, and ranks candidates based on their suitability for the role.

This project demonstrates how Machine Learning and NLP can simplify the recruitment process by reducing manual resume screening and helping recruiters identify the most suitable candidates efficiently.

---

# 🚀 Features

- ✅ Resume Text Preprocessing
- ✅ NLP-Based Skill Extraction
- ✅ Job Description Matching
- ✅ TF-IDF Vectorization
- ✅ Cosine Similarity Scoring
- ✅ Candidate Ranking
- ✅ Skill Gap Identification
- ✅ ATS-style Recommendation
- ✅ Interactive Streamlit Dashboard
- ✅ Candidate Analytics
- ✅ CSV Report Generation
- ✅ Data Visualization

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- spaCy
- Streamlit
- Plotly
- Matplotlib

---

# 📂 Project Structure

```
FUTURE_ML_03
│
├── app.py
├── streamlit_app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│      Resume/
│
├── outputs/
│      ranked_candidates.csv
│      top_candidates.png
│      similarity_distribution.png
│      skill_frequency.png
│
├── screenshots/
│      dashboard.png
│      ranking.png
│      analytics.png
│      candidate_details.png
│
└── src/
       data_loader.py
       preprocess.py
       ranking.py
       skill_matcher.py
       utils.py
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/AI-Resume-Screening-System.git
```

Move into the project folder

```bash
cd AI-Resume-Screening-System
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the ML pipeline

```bash
python app.py
```

Launch Streamlit

```bash
streamlit run streamlit_app.py
```

---

# 📊 Workflow

```
Resume Dataset
        │
        ▼
Resume Cleaning
        │
        ▼
Skill Extraction (NLP)
        │
        ▼
TF-IDF Vectorization
        │
        ▼
Cosine Similarity
        │
        ▼
Candidate Ranking
        │
        ▼
Skill Gap Analysis
        │
        ▼
ATS Recommendation
        │
        ▼
Interactive Dashboard
```

---

# 📈 Results

The system successfully:

- Processed **2484 resumes**
- Extracted relevant technical and soft skills
- Compared resumes with a Data Scientist job description
- Ranked candidates based on similarity and skill match
- Identified matched and missing skills
- Generated interactive visualizations and downloadable reports

---

# 📸 Project Screenshots

## 🏠 Dashboard

![Dashboard](screenshots/dashboard.png)

---

## 🏆 Candidate Ranking

![Ranking](screenshots/ranking.png)

---

## 📊 Analytics

![Analytics](screenshots/analytics.png)

---

## 📋 Candidate Details

![Candidate Details](screenshots/candidate_details.png)

---

# 🎯 Future Improvements

- Resume PDF Upload
- Job Description Upload
- Live Resume Parsing
- ATS Score (0–100)
- AI-Based Candidate Recommendation
- PDF Report Generation
- Cloud Deployment
- Multi-Role Screening

---

# 🎓 Internship

**Organization:** Future Interns

**Domain:** Machine Learning

**Task:** ML Task 3 – Resume Screening & Candidate Ranking System

---

# 👨‍💻 Developer

**Kumpati Agape**

AI & Machine Learning Student

---

## ⭐ If you like this project, don't forget to star the repository!
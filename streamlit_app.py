import streamlit as st
import pandas as pd
import os

# ----------------------------
# PAGE CONFIG
# ----------------------------

st.set_page_config(
    page_title="SmartHire AI",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------
# LOAD DATA
# ----------------------------

CSV_PATH = "outputs/ranked_candidates.csv"

if not os.path.exists(CSV_PATH):
    st.error("Run app.py first to generate ranked_candidates.csv")
    st.stop()

df = pd.read_csv(CSV_PATH)

# ----------------------------
# SIDEBAR
# ----------------------------

st.sidebar.title("💼 SmartHire AI")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "🏆 Candidate Ranking",
        "📊 Analytics",
        "📋 Candidate Details",
        "📥 Download",
        "ℹ About"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
"""
### Internship

Future Interns

Machine Learning Task 3

Resume Screening System
"""
)

# ----------------------------
# DASHBOARD
# ----------------------------

if page == "🏠 Dashboard":

    st.title("💼 SmartHire AI Dashboard")

    st.caption("AI Resume Screening & Candidate Ranking System")

    total = len(df)
    highest = round(df["Final Score"].max(),2)
    average = round(df["Final Score"].mean(),2)
    categories = df["Category"].nunique()

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("📄 Total Resumes",total)
    c2.metric("🏆 Highest Score",highest)
    c3.metric("📊 Average Score",average)
    c4.metric("📂 Categories",categories)

    st.divider()

    st.subheader("🥇 Best Candidate")

    top=df.iloc[0]

    left,right=st.columns([1,2])

    with left:

        st.success("TOP RANK")

        st.metric("Rank",int(top["Rank"]))

        st.metric("Similarity",f'{top["Similarity"]}%')

        st.metric("Final Score",top["Final Score"])

    with right:

        st.write("### Category")

        st.info(top["Category"])

        st.write("### Matched Skills")

        st.success(top["Matched Skills"])

        st.write("### Missing Skills")

        st.error(top["Missing Skills"])

    st.divider()

    st.subheader("🏆 Top 10 Candidates")

    cols=[
        "Rank",
        "Category",
        "Similarity",
        "Final Score"
    ]

    st.dataframe(
        df[cols].head(10),
        width="stretch",
        hide_index=True
    )

    st.success("Dashboard Loaded Successfully ✅")
    # ==========================================================
# CANDIDATE RANKING
# ==========================================================

elif page == "🏆 Candidate Ranking":

    st.title("🏆 Candidate Ranking")

    st.markdown("Browse and filter ranked candidates.")

    col1, col2 = st.columns(2)

    with col1:
        category = st.selectbox(
            "Select Category",
            ["All"] + sorted(df["Category"].unique().tolist())
        )

    with col2:
        minimum_score = st.slider(
            "Minimum Final Score",
            0,
            int(df["Final Score"].max()),
            0
        )

    filtered = df.copy()

    if category != "All":
        filtered = filtered[
            filtered["Category"] == category
        ]

    filtered = filtered[
        filtered["Final Score"] >= minimum_score
    ]

    st.write(f"### Total Candidates : {len(filtered)}")

    st.dataframe(
        filtered[
            [
                "Rank",
                "Category",
                "Similarity",
                "Final Score"
            ]
        ],
        width="stretch",
        hide_index=True
    )


# ==========================================================
# CANDIDATE DETAILS
# ==========================================================

elif page == "📋 Candidate Details":

    st.title("📋 Candidate Details")

    selected_rank = st.selectbox(
        "Select Candidate Rank",
        df["Rank"]
    )

    candidate = df[
        df["Rank"] == selected_rank
    ].iloc[0]

    c1, c2 = st.columns(2)

    with c1:

        st.metric(
            "Rank",
            int(candidate["Rank"])
        )

        st.metric(
            "Similarity",
            f"{candidate['Similarity']}%"
        )

        st.metric(
            "Final Score",
            candidate["Final Score"]
        )

    with c2:

        st.info(f"Category : {candidate['Category']}")

    st.divider()

    st.subheader("✅ Matched Skills")

    st.success(candidate["Matched Skills"])

    st.subheader("❌ Missing Skills")

    st.error(candidate["Missing Skills"])

    st.divider()

    score = candidate["Final Score"]

    if score >= 35:

        st.success("🟢 Recommendation : Strong Hire")

    elif score >= 25:

        st.info("🟡 Recommendation : Hire")

    elif score >= 15:

        st.warning("🟠 Recommendation : Consider")

    else:

        st.error("🔴 Recommendation : Not Recommended")


# ==========================================================
# DOWNLOAD
# ==========================================================

elif page == "📥 Download":

    st.title("📥 Download Results")

    st.write(
        "Download the ranked candidate report."
    )

    st.download_button(
        "⬇ Download ranked_candidates.csv",
        data=df.to_csv(index=False),
        file_name="ranked_candidates.csv",
        mime="text/csv"
    )

    st.success("Download Ready ✅")


# ==========================================================
# ABOUT
# ==========================================================

elif page == "ℹ About":

    st.title("ℹ About SmartHire AI")

    st.markdown("""
## AI Resume Screening & Candidate Ranking System

This project was developed as part of

**Future Interns – Machine Learning Task 3 (2026)**

### Features

- Resume Cleaning
- NLP Skill Extraction
- TF-IDF Vectorization
- Cosine Similarity
- Resume Ranking
- Skill Gap Analysis
- ATS Recommendation
- Streamlit Dashboard

### Technologies Used

- Python
- Pandas
- Scikit-learn
- NLP
- Streamlit
- Matplotlib

### Developer

Kumpati Agape
""")
# ==========================================================
# ANALYTICS
# ==========================================================

elif page == "📊 Analytics":

    import plotly.express as px

    st.title("📊 Analytics Dashboard")

    st.markdown("Interactive visualizations of candidate rankings and scores.")

    # --------------------------
    # Top 10 Candidates
    # --------------------------

    st.subheader("🏆 Top 10 Candidate Scores")

    top10 = df.head(10)

    fig = px.bar(
        top10,
        x="Category",
        y="Final Score",
        color="Final Score",
        text="Final Score",
        title="Top 10 Candidate Final Scores"
    )

    fig.update_layout(height=500)

    st.plotly_chart(fig, use_container_width=True)

    # --------------------------
    # Category Distribution
    # --------------------------

    st.subheader("📂 Resume Category Distribution")

    category_count = (
        df["Category"]
        .value_counts()
        .reset_index()
    )

    category_count.columns = ["Category", "Count"]

    fig2 = px.pie(
        category_count,
        values="Count",
        names="Category",
        hole=0.45,
        title="Candidate Categories"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # --------------------------
    # Final Score Distribution
    # --------------------------

    st.subheader("📈 Final Score Distribution")

    fig3 = px.histogram(
        df,
        x="Final Score",
        nbins=20,
        title="Distribution of Final Scores"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # --------------------------
    # Similarity Distribution
    # --------------------------

    st.subheader("📉 Similarity Distribution")

    fig4 = px.histogram(
        df,
        x="Similarity",
        nbins=20,
        title="Similarity Score Distribution"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # --------------------------
    # Highest Scoring Categories
    # --------------------------

    st.subheader("🥇 Average Score by Category")

    avg = (
        df.groupby("Category")["Final Score"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig5 = px.bar(
        avg,
        x="Category",
        y="Final Score",
        color="Final Score",
        title="Average Final Score by Category"
    )

    st.plotly_chart(fig5, use_container_width=True)
    # ==========================================================
# PROFESSIONAL FOOTER
# ==========================================================

st.markdown("---")

st.markdown(
    """
    <div style='text-align:center;'>

    ## 💼 SmartHire AI

    <b>AI Resume Screening & Candidate Ranking System</b>

    Developed as part of <b>Future Interns - Machine Learning Task 3 (2026)</b>

    ### 🚀 Technologies Used

    Python • Pandas • NLP • TF-IDF • Scikit-learn • Streamlit • Plotly • Matplotlib

    ---
    Made with ❤️ by <b>Kumpati Agape</b>

    </div>
    """,
    unsafe_allow_html=True
)
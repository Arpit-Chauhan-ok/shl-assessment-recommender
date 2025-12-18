import streamlit as st
from retrieval.recommender import recommend

st.set_page_config(
    page_title="SHL Assessment Recommender",
    layout="centered"
)

st.title("🔍 SHL Assessment Recommender")

query = st.text_area("Enter Job Description or Hiring Query")

if st.button("Recommend"):
    if query.strip():
        with st.spinner("Finding best SHL assessments..."):
            results = recommend(query, top_k=5)

        if not results:
            st.info("No suitable assessments found.")
        else:
            for r in results:
                st.write(f"**{r['rank']}. {r['assessment_name']}**")
                st.write(r["assessment_url"])
                st.write(f"Similarity score: {r['score']:.4f}")
                st.divider()
    else:
        st.warning("Please enter a job description.")

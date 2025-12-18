import streamlit as st
import requests

API_URL = "https://shl-assessment-api-vuft.onrender.com/recommend"

st.title("SHL Assessment Recommender")

query = st.text_area("Enter Job Description")

if st.button("Recommend"):
    if query.strip():
        response = requests.post(API_URL, json={
            "query": query,
            "top_k": 5
        })
        results = response.json()

        for r in results:
            st.write(f"**{r['rank']}. {r['assessment_name']}**")
            st.write(r["assessment_url"])
            st.write(f"Score: {r['score']:.4f}")
            st.divider()

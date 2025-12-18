import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi import FastAPI
from retrieval.recommender import recommend

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/recommend")
def recommend_api(payload: dict):
    query = payload.get("query", "")
    top_k = payload.get("top_k", 10)
    return recommend(query, top_k=top_k)

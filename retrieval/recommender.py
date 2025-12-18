# retrieval/recommender.py

import json
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

EMBEDDINGS_PATH = "embeddings/catalog_embeddings.npy"
META_PATH = "embeddings/catalog_metadata.json"
TEST_PATH = "data/test.csv"
OUT_PATH = "predictions.csv"

print("📥 Loading embeddings and metadata...")

embeddings = np.load(EMBEDDINGS_PATH)

with open(META_PATH, "r", encoding="utf-8") as f:
    catalog = json.load(f)

print(f"✅ Loaded {len(catalog)} catalog items")

model = SentenceTransformer("all-MiniLM-L6-v2")


def recommend(query: str, top_k: int = 5):
    """
    Recommend top-k SHL assessments for a given query.
    """
    query_emb = model.encode([query])
    sims = cosine_similarity(query_emb, embeddings)[0]

    top_indices = sims.argsort()[-top_k:][::-1]

    results = []
    for rank, i in enumerate(top_indices, start=1):
        item = catalog[i]
        results.append({
            "rank": rank,
            "assessment_name": item["name"],
            "assessment_url": item["url"],
            "score": float(sims[i])
        })

    return results


# -----------------------------
# Script mode (for evaluation)
# -----------------------------
if __name__ == "__main__":
    df_test = pd.read_cs

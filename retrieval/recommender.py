# retrieval/recommender.py

import json
import numpy as np

EMBEDDINGS_PATH = "embeddings/catalog_embeddings.npy"
META_PATH = "embeddings/catalog_metadata.json"

print("📥 Loading embeddings and metadata (cloud-safe)...")

embeddings = np.load(EMBEDDINGS_PATH)

with open(META_PATH, "r", encoding="utf-8") as f:
    catalog = json.load(f)

print(f"✅ Loaded {len(catalog)} catalog items")


def recommend(query: str, top_k: int = 5):
    """
    Lightweight keyword-based recommendation for cloud deployment.
    Semantic embeddings are precomputed offline.
    """
    query = query.lower()

    scores = []
    for item in catalog:
        text = (item["name"] + " " + item.get("description", "")).lower()
        score = sum(word in text for word in query.split())
        scores.append(score)

    top_indices = np.argsort(scores)[::-1][:top_k]

    results = []
    for rank, idx in enumerate(top_indices, start=1):
        item = catalog[idx]
        results.append({
            "rank": rank,
            "assessment_name": item["name"],
            "assessment_url": item["url"],
            "score": float(scores[idx])
        })

    return results

from sentence_transformers import SentenceTransformer
import numpy as np
import json
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = np.load("embeddings/catalog_embeddings.npy")

with open("embeddings/catalog_metadata.json") as f:
    catalog = json.load(f)

def recommend_semantic(query, top_k=5):
    query_emb = model.encode([query])
    sims = cosine_similarity(query_emb, embeddings)[0]

    top_indices = sims.argsort()[-top_k:][::-1]

    return [
        {
            "rank": i + 1,
            "assessment_name": catalog[idx]["name"],
            "assessment_url": catalog[idx]["url"],
            "score": float(sims[idx])
        }
        for i, idx in enumerate(top_indices)
    ]

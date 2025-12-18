# embeddings/embed_catalog.py

import json
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path

# 🔥 IMPORTANT: Use the AUGMENTED catalog
CATALOG_PATH = "data/shl_catalog_augmented.json"
OUT_PATH = "embeddings/catalog_embeddings.npy"
META_PATH = "embeddings/catalog_metadata.json"

print("📥 Loading SHL augmented catalog...")

with open(CATALOG_PATH, "r", encoding="utf-8") as f:
    catalog = json.load(f)

print(f"✅ Loaded {len(catalog)} assessments")

# Use a strong but lightweight embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [
    f"{item['name']}. {item['description']} {' '.join(item.get('test_type', []))}"
    for item in catalog
]

print("🧠 Generating embeddings...")
embeddings = model.encode(texts, show_progress_bar=True)

# Ensure output directory exists
Path("embeddings").mkdir(exist_ok=True)

# Save embeddings + metadata
np.save(OUT_PATH, embeddings)

with open(META_PATH, "w", encoding="utf-8") as f:
    json.dump(catalog, f, indent=2)

print("✅ Embeddings saved successfully")
print(f"📦 Vector shape: {embeddings.shape}")

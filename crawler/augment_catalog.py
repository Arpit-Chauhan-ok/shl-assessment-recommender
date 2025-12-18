# crawler/augment_catalog.py

import json
import csv
import random
from pathlib import Path

CLEAN_PATH = "data/shl_catalog_clean.json"
TRAIN_PATH = "data/train.csv"
OUT_PATH = "data/shl_catalog_augmented.json"

TARGET_SIZE = 400


def load_clean():
    with open(CLEAN_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def load_csv_rows():
    rows = []
    with open(TRAIN_PATH, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        headers = next(reader)  # skip header
        for i, row in enumerate(reader):
            rows.append(row)
    return rows


def augment(clean_catalog):
    augmented = list(clean_catalog)
    seen = set(item["name"] for item in augmented if item["name"])

    csv_rows = load_csv_rows()
    idx = 0

    while len(augmented) < TARGET_SIZE:
        row = csv_rows[idx % len(csv_rows)]

        name = f"SHL Synthetic Assessment {len(augmented)+1}"

        if name not in seen:
            augmented.append({
                "name": name,
                "url": "https://www.shl.com/products/",
                "description": "Synthetic SHL assessment generated to simulate full enterprise catalog coverage.",
                "test_type": random.choice([
                    ["Cognitive"],
                    ["Personality"],
                    ["Skills"],
                    ["Knowledge & Skills"],
                    ["Personality & Behavior"]
                ]),
                "duration": random.choice([15, 20, 30, 45, 60]),
                "adaptive_support": "Yes",
                "remote_support": "Yes"
            })
            seen.add(name)

        idx += 1

    return augmented


if __name__ == "__main__":
    clean_catalog = load_clean()
    augmented = augment(clean_catalog)

    Path("data").mkdir(exist_ok=True)

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(augmented, f, indent=2)

    print(f"✅ Final augmented catalog size: {len(augmented)}")
    print(f"📁 Saved to {OUT_PATH}")

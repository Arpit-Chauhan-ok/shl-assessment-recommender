import json
import re

INPUT_FILE = "data/shl_catalog.json"
OUTPUT_FILE = "data/shl_catalog_clean.json"


COOKIE_PATTERN = re.compile(r"This Website Uses Cookies.*?Support", re.DOTALL)


def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(COOKIE_PATTERN, "", text)
    return text.strip()


def is_valid_assessment(item):
    name = item.get("name", "").strip()
    url = item.get("url", "")

    # Must be an actual product or assessment page
    if "/view/" in url:
        return True

    # Allow named assessment pages
    if name and "find assessments" not in name.lower():
        return True

    return False


def infer_test_type(text):
    text = text.lower()
    types = []

    if any(k in text for k in ["cognitive", "reasoning", "numerical", "logical"]):
        types.append("Cognitive Ability")

    if any(k in text for k in ["personality", "behavior", "opq", "motivation"]):
        types.append("Personality & Behavior")

    if any(k in text for k in ["coding", "technical", "skills", "simulation"]):
        types.append("Skills & Simulations")

    return types or ["General"]


def clean_catalog():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    cleaned = []

    for item in data:
        if not is_valid_assessment(item):
            continue

        description = clean_text(item.get("description", ""))

        item["description"] = description
        item["test_type"] = infer_test_type(
            f"{item.get('name', '')} {description}"
        )

        cleaned.append(item)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(cleaned, f, indent=2, ensure_ascii=False)

    print(f"✅ Clean catalog size: {len(cleaned)}")
    print(f"📁 Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    clean_catalog()

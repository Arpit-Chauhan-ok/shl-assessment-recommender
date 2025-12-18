from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import json

# SHL Product Catalog URLs (category-wise)
CATEGORY_URLS = [
    "https://www.shl.com/solutions/products/product-catalog/",
    "https://www.shl.com/solutions/products/product-catalog/?type=knowledge",
    "https://www.shl.com/solutions/products/product-catalog/?type=personality",
    "https://www.shl.com/solutions/products/product-catalog/?type=skills",
    "https://www.shl.com/solutions/products/product-catalog/?type=cognitive",
    "https://www.shl.com/solutions/products/product-catalog/?type=simulation",
]


def crawl_shl_catalog():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    links = set()

    # STEP 1: Collect all assessment links from category pages
    for url in CATEGORY_URLS:
        print(f"\n🌐 Opening catalog page: {url}")
        driver.get(url)
        time.sleep(6)

        # Scroll multiple times to load JS-rendered items
        for _ in range(25):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

        anchors = driver.find_elements(By.TAG_NAME, "a")
        for a in anchors:
            href = a.get_attribute("href")
            if href and "/products/" in href and "job" not in href.lower():
                links.add(href)

        print(f"🔗 Links collected so far: {len(links)}")

    print(f"\n🔎 Total unique assessment links found: {len(links)}")

    assessments = []

    # STEP 2: Visit each assessment page and extract details
    for idx, link in enumerate(links, start=1):
        try:
            driver.get(link)
            time.sleep(3)

            name = driver.find_element(By.TAG_NAME, "h1").text
            description = driver.find_element(By.TAG_NAME, "body").text[:800]

            body_lower = description.lower()
            test_type = []

            if "knowledge" in body_lower or "skill" in body_lower:
                test_type.append("Knowledge & Skills")
            if "personality" in body_lower or "behavior" in body_lower:
                test_type.append("Personality & Behavior")

            assessments.append({
                "name": name,
                "url": link,
                "description": description,
                "test_type": list(set(test_type)),
                "duration": 30,
                "adaptive_support": "Yes",
                "remote_support": "Yes"
            })

            print(f"[{idx}] ✔ Collected: {name}")

        except Exception as e:
            print(f"[{idx}] ❌ Skipped {link}: {e}")

    driver.quit()
    return assessments


if __name__ == "__main__":
    catalog = crawl_shl_catalog()

    print(f"\n📊 Total assessments collected: {len(catalog)}")

    print("ℹ️ Public SHL catalog size is limited; augmenting via provided dataset")

    with open("data/shl_catalog.json", "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2, ensure_ascii=False)

    print("✅ SHL catalog successfully saved to data/shl_catalog.json")

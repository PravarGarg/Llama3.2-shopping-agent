
import json
import os
import time
from pathlib import Path

import requests

CACHE_FILE = Path("live_cache.json")
CACHE_SECONDS = 24 * 60 * 60  # reuse saved results for one day

# Titles with these phrases are extras, not the product itself.
# Don't add "cable" or "case": real earphones mention those too.
ACCESSORIES = ["back cover", "case cover", "cover for", "case for",
               "charger for", "strap for", "cable for",
               "screen guard", "screen protector", "tempered glass"]


def fetch_results(query, max_price):
    """Get results from the saved file if they are fresh, otherwise from SerpApi."""
    cache = {}
    if CACHE_FILE.exists():
        cache = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    cache_key = f"{query}|{max_price}"
    saved = cache.get(cache_key)
    if saved and time.time() - saved["time"] < CACHE_SECONDS:
        print("  [live] using saved results")
        return saved["results"]

    api_key = os.environ.get("SERPAPI_KEY")
    if not api_key:
        raise RuntimeError("SERPAPI_KEY is not set")

    print("  [live] calling SerpApi")
    params = {"engine": "google_shopping", "q": query, "gl": "in", "hl": "en",
              "max_price": max_price, "api_key": api_key}
    try:
        data = requests.get("https://serpapi.com/search.json",
                            params=params, timeout=30).json()
    except requests.RequestException:
        # the original error contains the web address, which includes your key
        raise RuntimeError("Could not reach SerpApi") from None

    results = data.get("shopping_results", [])
    if not results:
        print("  [live]", data.get("error", "no results"))
        return []

    cache[cache_key] = {"time": time.time(), "results": results}
    CACHE_FILE.write_text(json.dumps(cache), encoding="utf-8")
    return results


def score(product):
    """Rating adjusted for how many people rated it.

    Every product starts with 50 imaginary ratings of 4.0, so a few real
    ratings can't move the score far. Unrated products go to the bottom.
    """
    if not product["rating"]:
        return 0
    count = product["rating_count"]
    return (product["rating"] * count + 4.0 * 50) / (count + 50)


def search_products(query: str, max_price: int) -> list:
    """Find the best products on sale right now within a budget.

    query: what to search for, such as "wired earphones"
    max_price: the highest price in rupees
    """
    query = query.lower().strip()
    max_price = int(max_price)
    if max_price <= 0:
        raise ValueError("The user has not given a budget. Ask them for a budget. "
                         "Do not search yet")

    products = []
    for item in fetch_results(query, max_price):
        title = item.get("title", "")
        price = item.get("extracted_price")
        if price is None or price > max_price:
            continue
        if any(phrase in title.lower() for phrase in ACCESSORIES):
            continue
        products.append({"id": item.get("product_id"), "name": title[:80],
                         "price": price, "rating": item.get("rating"),
                         "rating_count": item.get("reviews") or 0,
                         "shop": item.get("source")})

    # best score first; if two are equal, cheapest first
    products.sort(key=lambda p: (-score(p), p["price"]))

    # keep each name once
    unique, seen = [], set()
    for product in products:
        name = product["name"].lower()
        if name not in seen:
            seen.add(name)
            unique.append(product)
    return unique[:5]


if __name__ == "__main__":
    for p in search_products("wired earphones", 1000):
        print(p["price"], p["rating"], p["rating_count"], p["shop"], "|", p["name"])
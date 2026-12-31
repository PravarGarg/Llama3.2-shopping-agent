import os
import requests

params = {"engine": "google_shopping", "q": "wired earphones",
          "gl": "in", "hl": "en", "max_price": 1000,
          "api_key": os.environ["SERPAPI_KEY"]}
data = requests.get("https://serpapi.com/search.json", params=params, timeout=30).json()

print(data.get("error", "No errors"))
for p in data.get("shopping_results", [])[:10]:
    print(p.get("extracted_price"), p.get("rating"), p.get("reviews"),
          p.get("source"), "|", p.get("title"))
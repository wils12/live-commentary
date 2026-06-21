# data_collection.py
import os
import json
import requests
from pathlib import Path

API_KEY = "cito_9d8ce2f84d5dfbbc5218009f868ccee323e6d418c9c282a387af42294356f9c5"
CACHE_DIR = Path(__file__).parent / "data"
CACHE_DIR.mkdir(exist_ok=True)

def fetch_match_transcript(url: str) -> str:
    """Fetches a match transcript JSON from the given URL using the API key.
    Caches the raw JSON to `data/<slug>.json` and returns the file path.
    """
    slug = url.rstrip("/").split('/')[-1]
    cache_path = CACHE_DIR / f"{slug}.json"
    if cache_path.is_file():
        return str(cache_path)
    headers = {"Authorization": f"Bearer {API_KEY}"}
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(response.json(), f, ensure_ascii=False, indent=2)
    return str(cache_path)

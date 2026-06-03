import requests
import json
import os
from config import API_KEY, REGIONS, MAX_RESULTS, RAW_OUTPUT

def fetch_trending(region):
    url = "https://www.googleapis.com/youtube/v3/videos"
    params = {
        "part": "snippet,statistics",
        "chart": "mostPopular",
        "regionCode": region,
        "maxResults": MAX_RESULTS,
        "key": API_KEY
    }
    response = requests.get(url, params=params)
    return response.json()

def save_raw(data, region):
    os.makedirs(RAW_OUTPUT, exist_ok=True)
    path = f"{RAW_OUTPUT}/trending_{region}.json"
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"saved {region} -> {path}")

def run():
    for region in REGIONS:
        data = fetch_trending(region)
        save_raw(data, region)

if __name__ == "__main__":
    run()
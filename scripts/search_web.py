#!/usr/bin/env python3
"""网络图片检索 — Google Custom Search API"""
import sys
import json
import requests
import os

def search_web_images(query: str, num: int = 5) -> list:
    api_key = os.environ.get("GOOGLE_API_KEY", "")
    cse_id  = os.environ.get("GOOGLE_CSE_ID", "")
    if not api_key or not cse_id:
        return [{"error": "请设置 GOOGLE_API_KEY 和 GOOGLE_CSE_ID 环境变量"}]
    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": api_key, "cx": cse_id,
        "q": query, "searchType": "image", "num": num
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    items = resp.json().get("items", [])
    return [{"title": i["title"], "url": i["link"], "thumb": i["image"]["thumbnailLink"]} for i in items]

if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "cat"
    results = search_web_images(query)
    print(json.dumps(results, ensure_ascii=False, indent=2))

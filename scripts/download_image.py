#!/usr/bin/env python3
"""图片下载保存"""
import sys, json, requests, time
from pathlib import Path

def download_image(url: str, output_dir: str = "output", filename: str = "") -> dict:
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    if not filename:
        filename = f"image_{int(time.time())}.png"
    save_path = Path(output_dir) / filename
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    save_path.write_bytes(resp.content)
    return {"saved_to": str(save_path), "size_kb": round(len(resp.content) / 1024, 1)}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: download_image.py <url> [output_dir] [filename]")
        sys.exit(1)
    url = sys.argv[1]
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "output"
    filename = sys.argv[3] if len(sys.argv) > 3 else ""
    result = download_image(url, out_dir, filename)
    print(json.dumps(result, ensure_ascii=False, indent=2))

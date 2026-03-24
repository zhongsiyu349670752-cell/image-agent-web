#!/usr/bin/env python3
"""本地图片检索 — 文件名匹配 + Claude Vision 语义搜索"""
import sys, os, json, base64
from pathlib import Path
import anthropic

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

def encode_image(path: Path) -> str:
    return base64.standard_b64encode(path.read_bytes()).decode()

def search_local_images(query: str, directory: str = "output", top_k: int = 5) -> list:
    client = anthropic.Anthropic()
    dir_path = Path(directory)
    if not dir_path.exists():
        return [{"error": f"目录不存在: {directory}"}]

    images = [p for p in dir_path.rglob("*") if p.suffix.lower() in SUPPORTED]
    if not images:
        return [{"error": "目录中没有图片"}]

    # 第一步：文件名快速过滤
    candidates = [p for p in images if query.lower() in p.name.lower()]

    # 不够则用 Vision 语义匹配
    if len(candidates) < top_k:
        for img_path in images:
            if img_path in candidates:
                continue
            suffix = img_path.suffix.lower()
            media = "image/jpeg" if suffix in {".jpg", ".jpeg"} else f"image/{suffix[1:]}"
            resp = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=64,
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "image", "source": {"type": "base64", "media_type": media, "data": encode_image(img_path)}},
                        {"type": "text", "text": f'这张图片和"{query}"相关吗？只回答 yes 或 no。'}
                    ]
                }]
            )
            if "yes" in resp.content[0].text.lower():
                candidates.append(img_path)
            if len(candidates) >= top_k:
                break

    return [{"file": str(p), "name": p.name} for p in candidates[:top_k]]

if __name__ == "__main__":
    query = sys.argv[1] if len(sys.argv) > 1 else ""
    directory = sys.argv[2] if len(sys.argv) > 2 else "output"
    results = search_local_images(query, directory)
    print(json.dumps(results, ensure_ascii=False, indent=2))

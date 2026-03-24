#!/usr/bin/env python3
"""局部图片编辑 — Replicate Inpainting"""
import sys, json, os, base64
from pathlib import Path
import replicate

def load_image_as_uri(source: str) -> str:
    """本地文件转 data URI，URL 直接返回"""
    if source.startswith("http"):
        return source
    data = Path(source).read_bytes()
    b64 = base64.standard_b64encode(data).decode()
    return f"data:image/png;base64,{b64}"

def edit_image(image_source: str, edit_prompt: str) -> dict:
    os.environ.setdefault("REPLICATE_API_TOKEN", os.environ.get("REPLICATE_API_KEY", ""))
    image_uri = load_image_as_uri(image_source)
    output = replicate.run(
        "stability-ai/stable-diffusion-inpainting:95b7223104132402a9ae91cc677285bc5eb997834bd2349fa486f53910fd68b3",
        input={
            "image": image_uri,
            "prompt": edit_prompt,
            "num_inference_steps": 25,
            "guidance_scale": 7.5,
        }
    )
    url = output[0] if isinstance(output, list) else str(output)
    return {"url": url, "edit_prompt": edit_prompt, "source": image_source}

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: edit_image.py <image_path_or_url> <edit_prompt>")
        sys.exit(1)
    result = edit_image(sys.argv[1], sys.argv[2])
    print(json.dumps(result, ensure_ascii=False, indent=2))

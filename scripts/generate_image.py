#!/usr/bin/env python3
"""文生图 — Replicate Stable Diffusion XL"""
import sys, json, os
import replicate

def generate_image(prompt: str, negative_prompt: str = "", width: int = 1024, height: int = 1024) -> dict:
    os.environ.setdefault("REPLICATE_API_TOKEN", os.environ.get("REPLICATE_API_KEY", ""))
    output = replicate.run(
        "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
        input={
            "prompt": prompt,
            "negative_prompt": negative_prompt or "blurry, low quality, distorted",
            "width": width,
            "height": height,
            "num_inference_steps": 30,
            "guidance_scale": 7.5,
        }
    )
    url = output[0] if isinstance(output, list) else str(output)
    return {"url": url, "prompt": prompt}

if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]) or "a beautiful landscape"
    result = generate_image(prompt)
    print(json.dumps(result, ensure_ascii=False, indent=2))

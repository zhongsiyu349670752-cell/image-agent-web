import sys, time
from pathlib import Path
from fastapi import APIRouter

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from generate_image import generate_image
from download_image import download_image

router = APIRouter()


def ok(data):
    return {"success": True, "data": data, "error": None}


def err(msg):
    return {"success": False, "data": None, "error": msg}


@router.post("/generate")
async def generate(body: dict):
    prompt = body.get("prompt", "").strip()
    if not prompt:
        return err("请输入图片描述")
    try:
        result = generate_image(
            prompt=prompt,
            negative_prompt=body.get("negative_prompt", ""),
            width=body.get("width", 1024),
            height=body.get("height", 1024),
        )
        filename = f"gen_{int(time.time())}.png"
        saved = download_image(result["url"], "output", filename)
        return ok({**result, **saved, "filename": filename})
    except Exception as e:
        return err(str(e))

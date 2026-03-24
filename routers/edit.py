import sys, time
from pathlib import Path
from fastapi import APIRouter, UploadFile, File

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from edit_image import edit_image
from download_image import download_image

router = APIRouter()


def ok(data):
    return {"success": True, "data": data, "error": None}


def err(msg):
    return {"success": False, "data": None, "error": msg}


@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    """上传原图供编辑使用"""
    Path("uploads").mkdir(exist_ok=True)
    filename = f"upload_{int(time.time())}_{file.filename}"
    save_path = Path("uploads") / filename
    save_path.write_bytes(await file.read())
    return ok({"filename": filename, "path": str(save_path)})


@router.post("/edit")
async def edit(body: dict):
    source = body.get("source", "").strip()
    prompt = body.get("prompt", "").strip()
    if not source or not prompt:
        return err("请提供原图和编辑描述")
    try:
        result = edit_image(source, prompt)
        filename = f"edit_{int(time.time())}.png"
        saved = download_image(result["url"], "output", filename)
        return ok({**result, **saved, "filename": filename})
    except Exception as e:
        return err(str(e))

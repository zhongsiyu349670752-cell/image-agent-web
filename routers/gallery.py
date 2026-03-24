import sys, time
from pathlib import Path
from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter()
SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".gif"}


def ok(data):
    return {"success": True, "data": data, "error": None}


def err(msg):
    return {"success": False, "data": None, "error": msg}


@router.get("/gallery")
async def gallery():
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    images = sorted(
        [p for p in output_dir.iterdir() if p.suffix.lower() in SUPPORTED],
        key=lambda p: p.stat().st_mtime,
        reverse=True
    )
    return ok([
        {"filename": p.name, "url": f"/output/{p.name}", "size_kb": round(p.stat().st_size / 1024, 1)}
        for p in images
    ])


@router.get("/image/{filename}")
async def get_image(filename: str):
    path = Path("output") / filename
    if not path.exists():
        path = Path("uploads") / filename
    if path.exists():
        return FileResponse(str(path))
    return err("图片不存在")


@router.post("/download")
async def download(body: dict):
    sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
    from download_image import download_image as _dl
    url = body.get("url", "")
    if not url:
        return err("请提供图片 URL")
    try:
        filename = f"dl_{int(time.time())}.png"
        result = _dl(url, "output", filename)
        return ok(result)
    except Exception as e:
        return err(str(e))

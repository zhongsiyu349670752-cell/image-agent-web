import sys, base64
from pathlib import Path
from fastapi import APIRouter, UploadFile, File
import anthropic

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from search_web import search_web_images
from search_local import search_local_images

router = APIRouter()


def ok(data):
    return {"success": True, "data": data, "error": None}


def err(msg):
    return {"success": False, "data": None, "error": msg}


@router.post("/search/web")
async def search_web(body: dict):
    query = body.get("query", "")
    if not query:
        return err("请输入搜索关键词")
    try:
        results = search_web_images(query, num=body.get("num", 8))
        return ok(results)
    except Exception as e:
        return err(str(e))


@router.post("/search/local")
async def search_local(body: dict):
    query = body.get("query", "")
    directory = body.get("directory", "output")
    try:
        results = search_local_images(query, directory)
        return ok(results)
    except Exception as e:
        return err(str(e))


@router.post("/search/image-analyze")
async def analyze_image(file: UploadFile = File(...)):
    """上传图片，用 Claude Vision 提取关键词"""
    try:
        content = await file.read()
        b64 = base64.standard_b64encode(content).decode()
        media_type = file.content_type or "image/jpeg"
        client = anthropic.Anthropic()
        resp = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=128,
            messages=[{
                "role": "user",
                "content": [
                    {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": b64}},
                    {"type": "text", "text": "用5个以内的英文关键词描述这张图片的主要内容，用逗号分隔，只输出关键词。"}
                ]
            }]
        )
        keywords = resp.content[0].text.strip()
        return ok({"keywords": keywords})
    except Exception as e:
        return err(str(e))

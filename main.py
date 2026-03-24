import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from routers import search, generate, edit, gallery

app = FastAPI(title="Image Agent")

# 路由
app.include_router(search.router, prefix="/api")
app.include_router(generate.router, prefix="/api")
app.include_router(edit.router, prefix="/api")
app.include_router(gallery.router, prefix="/api")

# 静态文件
app.mount("/static", StaticFiles(directory="static"), name="static")

# 输出目录静态服务
os.makedirs("output", exist_ok=True)
os.makedirs("uploads", exist_ok=True)
app.mount("/output", StaticFiles(directory="output"), name="output")

@app.get("/")
async def root():
    return FileResponse("static/index.html")

@app.get("/{page}")
async def pages(page: str):
    html_file = f"static/{page}.html"
    if os.path.exists(html_file):
        return FileResponse(html_file)
    return FileResponse("static/index.html")

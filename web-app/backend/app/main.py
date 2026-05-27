import sys
from pathlib import Path
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.database import engine, Base
from app.routers import users, posts, friends, chat, reports
from app.seed import seed_fake_data

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(title="OmniSocial API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/api/users")
app.include_router(posts.router, prefix="/api/posts")
app.include_router(friends.router, prefix="/api/friends")
app.include_router(chat.router, prefix="/api/chat")
app.include_router(reports.router, prefix="/api/reports")

# ========== 静态文件服务 (SPA fallback) ==========
if getattr(sys, 'frozen', False):
    static_dir = Path(sys._MEIPASS)
else:
    static_dir = Path(__file__).parent.parent.parent / "frontend" / "dist"

if (static_dir / "assets").exists():
    app.mount("/assets", StaticFiles(directory=str(static_dir / "assets")), name="assets")


@app.get("/{full_path:path}")
async def serve_spa(full_path: str):
    """SPA fallback：所有非 API 路径返回 index.html"""
    if full_path.startswith("api/"):
        raise HTTPException(status_code=404)
    file_path = static_dir / full_path
    if file_path.exists() and file_path.is_file():
        return FileResponse(file_path)
    return FileResponse(static_dir / "index.html")


@app.on_event("startup")
def startup_event():
    seed_fake_data()
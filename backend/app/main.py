from dotenv import load_dotenv
load_dotenv() 

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import auth, groups, houses, notifications

app = FastAPI(
    title="SPTR â€” Sistem Pengurusan Tahlil Raya",
    description="API untuk mengurus lawatan tahlil dari rumah ke rumah semasa Hari Raya",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_PREFIX = "/api/v1"
app.include_router(auth.router, prefix=API_PREFIX)
app.include_router(groups.router, prefix=API_PREFIX)
app.include_router(houses.router, prefix=API_PREFIX)
app.include_router(notifications.router, prefix=API_PREFIX)

@app.get("/", tags=["Health"])
async def root():
    return {"success": True, "message": "SPTR API berjalan / SPTR API is running", "data": {"version": "1.0.0", "docs": "/docs"}}

@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok"}
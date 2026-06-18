import os
os.environ.setdefault("SUPABASE_URL")
os.environ.setdefault("SUPABASE_ANON_KEY")
os.environ.setdefault("SUPABASE_SERVICE_KEY")
os.environ.setdefault("SECRET_KEY")
os.environ.setdefault("ALLOWED_ORIGINS", "http://localhost:5173")
os.environ.setdefault("APP_ENV", "development")
os.environ.setdefault("VAPID_PUBLIC_KEY", "")
os.environ.setdefault("VAPID_PRIVATE_KEY", "")
os.environ.setdefault("VAPID_EMAIL", "mailto:admin@example.com")
os.environ.setdefault("DATABASE_URL")

from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    SUPABASE_URL: str
    SUPABASE_ANON_KEY: str
    SUPABASE_SERVICE_KEY: str
    APP_ENV: str = "development"
    SECRET_KEY: str
    ALLOWED_ORIGINS: str = "http://localhost:5173"
    VAPID_PUBLIC_KEY: str = ""
    VAPID_PRIVATE_KEY: str = ""
    VAPID_EMAIL: str = "mailto:admin@example.com"
    DATABASE_URL: str = ""
    model_config = {"extra": "ignore"}

@lru_cache()
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
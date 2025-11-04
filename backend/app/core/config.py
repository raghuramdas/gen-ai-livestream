"""
Configuration management for GenFeed backend
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # App
    APP_NAME: str = "GenFeed"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True

    # Database
    DATABASE_URL: str = "postgresql://localhost/genfeed"

    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0

    # AWS S3
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_REGION: str = "us-east-1"
    S3_BUCKET_NAME: str = "genfeed-videos"

    # Video Generation
    VIDEO_GEN_PROVIDER: str = "mock"  # "mock", "pika", "runway"
    PIKA_API_KEY: str = ""
    RUNWAY_API_KEY: str = ""

    # Auth
    AUTH_PROVIDER: str = "clerk"  # "clerk" or "supabase"
    CLERK_SECRET_KEY: str = ""
    SUPABASE_URL: str = ""
    SUPABASE_KEY: str = ""

    # Content Moderation
    OPENAI_API_KEY: str = ""
    ENABLE_CONTENT_FILTERING: bool = True

    # API Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 10

    # CORS
    CORS_ORIGINS: list[str] = ["*"]

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()

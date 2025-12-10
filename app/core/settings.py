from functools import lru_cache

from pydantic import PostgresDsn
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    DATABASE_URL: PostgresDsn

    DB_POOL_SIZE: int = 20
    DB_MAX_OVERFLOW: int = 10


@lru_cache
def get_settings() -> Settings:
    """Get application settings."""
    return Settings()

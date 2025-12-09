from pydantic import PostgresDsn
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    DATABASE_URL: PostgresDsn

    DB_POOL_SIZE: int = 20
    DB_MAX_OVERFLOW: int = 10


settings = Settings()

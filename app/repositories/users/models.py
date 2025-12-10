from sqlalchemy.orm import Mapped

from app.core.db import BaseModel


class User(BaseModel):
    """User model."""

    __tablename__ = "users"

    name: Mapped[str]

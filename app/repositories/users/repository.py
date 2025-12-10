from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_session
from app.repositories.users.models import User
from app.schemas import users


class UsersRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_user_by_id(self, user_id: int) -> users.UserRead | None:
        user = await self.session.get(User, user_id)
        if not user:
            return None
        return users.UserRead.model_validate(user)

    async def add_user(self, user_data: users.UserCreate) -> users.UserRead:
        user = User(**user_data.model_dump())
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return users.UserRead.model_validate(user)


def get_user_repository(
    session: AsyncSession = Depends(get_session),
) -> UsersRepository:
    return UsersRepository(session)

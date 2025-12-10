from fastapi import Depends

from app.repositories.users.repository import UsersRepository, get_user_repository
from app.schemas import users


class UserNotFound(Exception):
    pass


class UsersService:
    def __init__(self, users_repo: UsersRepository):
        self.users_repo = users_repo

    async def get_user(self, user_id: int) -> users.UserRead:
        user = await self.users_repo.get_user_by_id(user_id)
        if not user:
            raise UserNotFound
        return user

    async def create_user(self, user_data: users.UserCreate) -> users.UserRead:
        return await self.users_repo.add_user(user_data)


def get_user_service(
    users_repo: UsersRepository = Depends(get_user_repository),
) -> UsersService:
    return UsersService(users_repo)

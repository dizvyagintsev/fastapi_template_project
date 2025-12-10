import os

# Set a dummy DATABASE_URL to satisfy settings validation during test collection.
os.environ["DATABASE_URL"] = "postgresql+asyncpg://test:test@localhost/testdb"

import pytest
from unittest.mock import AsyncMock

from app.schemas import users as user_schemas
from app.services.users import UserNotFound, UsersService


@pytest.fixture
def mock_users_repo() -> AsyncMock:
    """Fixture for a mocked users repository."""
    return AsyncMock()


@pytest.fixture
def users_service(mock_users_repo: AsyncMock) -> UsersService:
    """Fixture for the UsersService, initialized with a mocked repository."""
    return UsersService(users_repo=mock_users_repo)


@pytest.mark.asyncio
class TestUsersService:
    """Test suite for UsersService."""

    async def test_get_user_found(
        self, users_service: UsersService, mock_users_repo: AsyncMock
    ):
        """Test getting a user that exists."""
        user_id = 1
        expected_user = user_schemas.UserRead(
            id=user_id, name="Denis",
        )
        mock_users_repo.get_user_by_id.return_value = expected_user

        user = await users_service.get_user(user_id)

        mock_users_repo.get_user_by_id.assert_awaited_once_with(user_id)
        assert user == expected_user

    async def test_get_user_not_found(
        self, users_service: UsersService, mock_users_repo: AsyncMock
    ):
        """Test getting a user that does not exist."""
        user_id = 1
        mock_users_repo.get_user_by_id.return_value = None

        with pytest.raises(UserNotFound):
            await users_service.get_user(user_id)

        mock_users_repo.get_user_by_id.assert_awaited_once_with(user_id)

    async def test_create_user(
        self, users_service: UsersService, mock_users_repo: AsyncMock
    ):
        """Test creating a new user."""
        user_data = user_schemas.UserCreate(
            name="Denis",
        )
        created_user = user_schemas.UserRead(
            id=1, name="Denis",
        )
        mock_users_repo.add_user.return_value = created_user

        new_user = await users_service.create_user(user_data)

        mock_users_repo.add_user.assert_awaited_once_with(user_data)
        assert new_user == created_user

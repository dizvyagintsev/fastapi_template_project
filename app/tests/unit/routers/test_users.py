import os

# Set a dummy DATABASE_URL to satisfy settings validation during test collection.
os.environ["DATABASE_URL"] = "postgresql+asyncpg://test:test@localhost/testdb"

import pytest
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

from app.main import app
from app.schemas import users as user_schemas
from app.services.users import UserNotFound, get_user_service


@pytest.fixture
def mock_users_service() -> AsyncMock:
    """Fixture for a mocked users service."""
    return AsyncMock()


@pytest.fixture
def client(mock_users_service: AsyncMock) -> TestClient:
    """Fixture for an async test client with mocked user service."""
    app.dependency_overrides[get_user_service] = lambda: mock_users_service
    return TestClient(app)


class TestUsersRouter:
    """Test suite for the users router."""
    def test_create_user(
        self, client: TestClient, mock_users_service: AsyncMock
    ):
        """Test creating a user successfully."""
        user_data = {"email": "test@example.com", "password": "password", "name": "Test User"}
        expected_user = user_schemas.UserRead(
            id=1, email="test@example.com", is_active=True, name="Test User"
        )
        mock_users_service.create_user.return_value = expected_user

        response = client.post("/api/v1/users/", json=user_data)

        assert response.status_code == 201
        assert response.json() == expected_user.model_dump()
        mock_users_service.create_user.assert_awaited_once()

        call_arg = mock_users_service.create_user.call_args.args[0]
        assert isinstance(call_arg, user_schemas.UserCreate)
        assert call_arg.email == user_data["email"]
        assert call_arg.password == user_data["password"]
        assert call_arg.name == user_data["name"]

    def test_get_user_found(
        self, client: TestClient, mock_users_service: AsyncMock
    ):
        """Test getting a user by ID when the user exists."""
        user_id = 1
        expected_user = user_schemas.UserRead(
            id=user_id, email="test@example.com", is_active=True, name="Test User"
        )
        mock_users_service.get_user.return_value = expected_user

        response = client.get(f"/api/v1/users/{user_id}")

        assert response.status_code == 200
        assert response.json() == expected_user.model_dump()
        mock_users_service.get_user.assert_awaited_once_with(user_id)

    def test_get_user_not_found(
        self, client: TestClient, mock_users_service: AsyncMock
    ):
        """Test getting a user by ID when the user does not exist."""
        user_id = 999
        mock_users_service.get_user.side_effect = UserNotFound

        response = client.get(f"/api/v1/users/{user_id}")

        assert response.status_code == 404
        assert response.json() == {"detail": "User not found"}
        mock_users_service.get_user.assert_awaited_once_with(user_id)

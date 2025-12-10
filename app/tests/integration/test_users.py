import os

import pytest
from httpx import AsyncClient

from app.main import app

# This needs to be set before the app is imported by the test runner.
os.environ["DATABASE_URL"] = os.getenv(
    "TEST_DATABASE_URL", "postgresql+asyncpg://postgres:postgres@db/app"
)


@pytest.fixture(scope="module")
async def client() -> AsyncClient:
    """Fixture for an async test client that hits the real application."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.mark.asyncio
class TestUsersIntegration:
    """Integration test suite for the users API."""

    async def test_create_and_get_user(self, client: AsyncClient):
        """Test creating a user and then retrieving them."""
        user_data = {
            "email": "integration.test@example.com",
            "password": "a-secure-password",
            "name": "Integration Test User",
        }
        response = await client.post("/api/v1/users/", json=user_data)
        assert response.status_code == 201
        created_user = response.json()
        assert created_user["email"] == user_data["email"]
        assert created_user["name"] == user_data["name"]
        assert "id" in created_user
        user_id = created_user["id"]

        # Retrieve the created user
        response = await client.get(f"/api/v1/users/{user_id}")
        assert response.status_code == 200
        retrieved_user = response.json()
        assert retrieved_user == created_user

    async def test_get_user_not_found(self, client: AsyncClient):
        """Test retrieving a user that does not exist."""
        non_existent_user_id = 99999
        response = await client.get(f"/api/v1/users/{non_existent_user_id}")
        assert response.status_code == 404
        assert response.json() == {"detail": "User not found"}

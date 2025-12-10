import os

import pytest
from fastapi.testclient import TestClient

from app.main import app

# This needs to be set before the app is imported by the test runner.
os.environ["DATABASE_URL"] = os.getenv(
    "TEST_DATABASE_URL", "postgresql+asyncpg://postgres:postgres@db/app"
)


@pytest.fixture(scope="module")
def client() -> TestClient:
    """Fixture for a test client that hits the real application."""
    with TestClient(app) as c:
        yield c


class TestUsersIntegration:
    """Integration test suite for the users API."""

    def test_create_and_get_user(self, client: TestClient):
        """Test creating a user and then retrieving them."""
        user_data = {
            "name": "Integration Test User",
        }
        response = client.post("/api/v1/users/", json=user_data)
        assert response.status_code == 201
        created_user = response.json()
        assert created_user["name"] == user_data["name"]
        assert "id" in created_user
        user_id = created_user["id"]

        # Retrieve the created user
        response = client.get(f"/api/v1/users/{user_id}")
        assert response.status_code == 200
        retrieved_user = response.json()
        assert retrieved_user == created_user

    def test_get_user_not_found(self, client: TestClient):
        """Test retrieving a user that does not exist."""
        non_existent_user_id = 99999
        response = client.get(f"/api/v1/users/{non_existent_user_id}")
        assert response.status_code == 404
        assert response.json() == {"detail": "User not found"}

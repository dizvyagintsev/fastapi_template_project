from typing import Any, Generator

import pytest
from starlette.testclient import TestClient

from app.main import app


@pytest.fixture(scope="module")
def client() -> Generator[TestClient, Any, None]:
    with TestClient(app) as c:
        yield c


class TestUsersIntegration:
    def test_create_and_get_user(self, client: TestClient) -> None:
        user_data = {"name": "Integration Test User"}

        resp = client.post("/api/v1/users/", json=user_data)
        assert resp.status_code == 201
        created_user = resp.json()
        assert created_user["name"] == user_data["name"]
        assert "id" in created_user
        user_id = created_user["id"]

        resp = client.get(f"/api/v1/users/{user_id}")
        assert resp.status_code == 200
        assert resp.json() == created_user

    def test_get_user_not_found(self, client: TestClient) -> None:
        resp = client.get("/api/v1/users/99999")
        assert resp.status_code == 404
        assert resp.json() == {"detail": "User not found"}

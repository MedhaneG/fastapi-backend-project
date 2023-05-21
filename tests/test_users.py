"""Tests for user endpoints."""
import pytest
from httpx import AsyncClient


async def get_auth_headers(client: AsyncClient) -> dict:
    """Helper: register and login, return auth headers."""
    await client.post("/api/v1/auth/register", json={
        "email": "authuser@example.com",
        "username": "authuser",
        "password": "testpass123",
    })
    resp = await client.post("/api/v1/auth/login", json={
        "email": "authuser@example.com",
        "password": "testpass123",
    })
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.mark.asyncio
class TestUserProfile:
    async def test_get_me(self, client: AsyncClient):
        headers = await get_auth_headers(client)
        response = await client.get("/api/v1/users/me", headers=headers)
        assert response.status_code == 200
        assert response.json()["email"] == "authuser@example.com"

    async def test_update_me(self, client: AsyncClient):
        headers = await get_auth_headers(client)
        response = await client.patch(
            "/api/v1/users/me",
            headers=headers,
            json={"full_name": "Updated Name"},
        )
        assert response.status_code == 200
        assert response.json()["full_name"] == "Updated Name"

    async def test_unauthorized(self, client: AsyncClient):
        response = await client.get("/api/v1/users/me")
        assert response.status_code == 401

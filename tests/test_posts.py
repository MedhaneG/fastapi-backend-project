"""Tests for post endpoints."""
import pytest
from httpx import AsyncClient


async def create_auth_user(client: AsyncClient) -> dict:
    """Create user and return auth headers."""
    import uuid
    uid = str(uuid.uuid4())[:8]
    await client.post("/api/v1/auth/register", json={
        "email": f"{uid}@example.com",
        "username": f"user_{uid}",
        "password": "testpass123",
    })
    resp = await client.post("/api/v1/auth/login", json={
        "email": f"{uid}@example.com",
        "password": "testpass123",
    })
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.mark.asyncio
class TestPosts:
    async def test_create_post(self, client: AsyncClient):
        headers = await create_auth_user(client)
        response = await client.post("/api/v1/posts/", headers=headers, json={
            "title": "My First Post",
            "content": "This is the content of my post.",
            "published": True,
        })
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "My First Post"
        assert data["slug"] == "my-first-post"

    async def test_list_posts(self, client: AsyncClient):
        headers = await create_auth_user(client)
        await client.post("/api/v1/posts/", headers=headers, json={
            "title": "Published Post",
            "content": "Content",
            "published": True,
        })
        response = await client.get("/api/v1/posts/")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data

    async def test_update_post(self, client: AsyncClient):
        headers = await create_auth_user(client)
        create_resp = await client.post("/api/v1/posts/", headers=headers, json={
            "title": "Original",
            "content": "Content",
        })
        post_id = create_resp.json()["id"]
        response = await client.patch(
            f"/api/v1/posts/{post_id}",
            headers=headers,
            json={"title": "Updated Title"},
        )
        assert response.status_code == 200
        assert response.json()["title"] == "Updated Title"

    async def test_delete_post(self, client: AsyncClient):
        headers = await create_auth_user(client)
        create_resp = await client.post("/api/v1/posts/", headers=headers, json={
            "title": "To Delete",
            "content": "Content",
        })
        post_id = create_resp.json()["id"]
        response = await client.delete(f"/api/v1/posts/{post_id}", headers=headers)
        assert response.status_code == 204

    async def test_unauthorized_create(self, client: AsyncClient):
        response = await client.post("/api/v1/posts/", json={
            "title": "No Auth",
            "content": "Content",
        })
        assert response.status_code == 401

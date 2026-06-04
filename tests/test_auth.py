import pytest


@pytest.mark.asyncio
async def test_register_success(async_client):
    resp = await async_client.post(
        "/api/v1/auth/register",
        json={"username": "newuser"},
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["code"] == 0
    assert data["data"]["username"] == "newuser"
    assert "api_key" in data["data"]


@pytest.mark.asyncio
async def test_register_duplicate(async_client):
    await async_client.post("/api/v1/auth/register", json={"username": "dup"})
    resp = await async_client.post("/api/v1/auth/register", json={"username": "dup"})
    assert resp.status_code == 409


@pytest.mark.asyncio
async def test_rotate_key(async_client):
    reg_resp = await async_client.post(
        "/api/v1/auth/register", json={"username": "rotate_test"}
    )
    api_key = reg_resp.json()["data"]["api_key"]
    headers = {"Authorization": f"Bearer {api_key}"}

    resp = await async_client.post("/api/v1/auth/rotate-key", headers=headers)
    assert resp.status_code == 200
    new_key = resp.json()["data"]["api_key"]
    assert new_key != api_key

import pytest
from datetime import datetime, timedelta, timezone


@pytest.mark.asyncio
async def test_create_countdown(async_client, test_user, auth_headers):
    future = (datetime.now(timezone.utc) + timedelta(days=7)).isoformat()
    resp = await async_client.post(
        "/api/v1/countdowns",
        headers=auth_headers,
        json={"title": "Deadline", "target_time": future},
    )
    assert resp.status_code == 201
    data = resp.json()["data"]
    assert data["title"] == "Deadline"
    assert data["remaining_seconds"] > 0


@pytest.mark.asyncio
async def test_list_countdowns(async_client, test_user, auth_headers):
    future = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()
    await async_client.post(
        "/api/v1/countdowns",
        headers=auth_headers,
        json={"title": "C1", "target_time": future},
    )
    resp = await async_client.get("/api/v1/countdowns", headers=auth_headers)
    assert resp.json()["data"]["total"] == 1


@pytest.mark.asyncio
async def test_delete_countdown(async_client, test_user, auth_headers):
    future = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()
    create_resp = await async_client.post(
        "/api/v1/countdowns",
        headers=auth_headers,
        json={"title": "Delete", "target_time": future},
    )
    cd_id = create_resp.json()["data"]["id"]
    await async_client.delete(f"/api/v1/countdowns/{cd_id}", headers=auth_headers)
    resp = await async_client.get(f"/api/v1/countdowns/{cd_id}", headers=auth_headers)
    assert resp.status_code == 404

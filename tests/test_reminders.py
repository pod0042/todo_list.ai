import pytest
from datetime import datetime, timedelta, timezone


@pytest.mark.asyncio
async def test_create_reminder(async_client, test_user, auth_headers):
    future = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
    resp = await async_client.post(
        "/api/v1/reminders",
        headers=auth_headers,
        json={"title": "Remind me", "remind_at": future},
    )
    assert resp.status_code == 201
    data = resp.json()["data"]
    assert data["title"] == "Remind me"


@pytest.mark.asyncio
async def test_list_reminders(async_client, test_user, auth_headers):
    future = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
    await async_client.post(
        "/api/v1/reminders",
        headers=auth_headers,
        json={"title": "R1", "remind_at": future},
    )
    resp = await async_client.get("/api/v1/reminders", headers=auth_headers)
    assert resp.json()["data"]["total"] == 1


@pytest.mark.asyncio
async def test_mark_reminder_completed(async_client, test_user, auth_headers):
    future = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
    create_resp = await async_client.post(
        "/api/v1/reminders",
        headers=auth_headers,
        json={"title": "Done", "remind_at": future},
    )
    r_id = create_resp.json()["data"]["id"]
    resp = await async_client.put(
        f"/api/v1/reminders/{r_id}",
        headers=auth_headers,
        json={"completed": True},
    )
    assert resp.json()["data"]["completed"] is True

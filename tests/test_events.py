import pytest
from datetime import datetime, timezone


@pytest.mark.asyncio
async def test_create_event(async_client, test_user, auth_headers):
    resp = await async_client.post(
        "/api/v1/events",
        headers=auth_headers,
        json={
            "title": "Meeting",
            "start_time": "2026-06-10T09:00:00Z",
            "end_time": "2026-06-10T10:00:00Z",
        },
    )
    assert resp.status_code == 201
    data = resp.json()["data"]
    assert data["title"] == "Meeting"


@pytest.mark.asyncio
async def test_list_events(async_client, test_user, auth_headers):
    await async_client.post(
        "/api/v1/events",
        headers=auth_headers,
        json={"title": "E1", "start_time": "2026-06-10T09:00:00Z"},
    )
    await async_client.post(
        "/api/v1/events",
        headers=auth_headers,
        json={"title": "E2", "start_time": "2026-06-11T09:00:00Z"},
    )
    resp = await async_client.get("/api/v1/events", headers=auth_headers)
    assert resp.json()["data"]["total"] == 2

    resp = await async_client.get(
        "/api/v1/events",
        headers=auth_headers,
        params={"start_from": "2026-06-11T00:00:00Z"},
    )
    assert resp.json()["data"]["total"] == 1


@pytest.mark.asyncio
async def test_update_event(async_client, test_user, auth_headers):
    create_resp = await async_client.post(
        "/api/v1/events",
        headers=auth_headers,
        json={"title": "Old", "start_time": "2026-06-10T09:00:00Z"},
    )
    event_id = create_resp.json()["data"]["id"]
    resp = await async_client.put(
        f"/api/v1/events/{event_id}",
        headers=auth_headers,
        json={"title": "Updated", "all_day": True},
    )
    assert resp.json()["data"]["title"] == "Updated"
    assert resp.json()["data"]["all_day"] is True


@pytest.mark.asyncio
async def test_delete_event(async_client, test_user, auth_headers):
    create_resp = await async_client.post(
        "/api/v1/events",
        headers=auth_headers,
        json={"title": "Delete", "start_time": "2026-06-10T09:00:00Z"},
    )
    event_id = create_resp.json()["data"]["id"]
    await async_client.delete(f"/api/v1/events/{event_id}", headers=auth_headers)
    resp = await async_client.get(f"/api/v1/events/{event_id}", headers=auth_headers)
    assert resp.status_code == 404

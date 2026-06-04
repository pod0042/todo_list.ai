import pytest


@pytest.mark.asyncio
async def test_create_todo(async_client, test_user, auth_headers):
    resp = await async_client.post(
        "/api/v1/todos",
        headers=auth_headers,
        json={"title": "Test todo", "description": "Test desc"},
    )
    assert resp.status_code == 201
    data = resp.json()["data"]
    assert data["title"] == "Test todo"
    assert data["description"] == "Test desc"


@pytest.mark.asyncio
async def test_list_todos(async_client, test_user, auth_headers):
    await async_client.post(
        "/api/v1/todos", headers=auth_headers, json={"title": "Todo 1"}
    )
    await async_client.post(
        "/api/v1/todos", headers=auth_headers, json={"title": "Todo 2"}
    )
    resp = await async_client.get("/api/v1/todos", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()["data"]
    assert data["total"] == 2


@pytest.mark.asyncio
async def test_get_todo(async_client, test_user, auth_headers):
    create_resp = await async_client.post(
        "/api/v1/todos", headers=auth_headers, json={"title": "Get me"}
    )
    todo_id = create_resp.json()["data"]["id"]
    resp = await async_client.get(f"/api/v1/todos/{todo_id}", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["data"]["title"] == "Get me"


@pytest.mark.asyncio
async def test_update_todo(async_client, test_user, auth_headers):
    create_resp = await async_client.post(
        "/api/v1/todos", headers=auth_headers, json={"title": "Old title"}
    )
    todo_id = create_resp.json()["data"]["id"]
    resp = await async_client.put(
        f"/api/v1/todos/{todo_id}",
        headers=auth_headers,
        json={"title": "New title", "completed": True},
    )
    assert resp.status_code == 200
    data = resp.json()["data"]
    assert data["title"] == "New title"
    assert data["completed"] is True


@pytest.mark.asyncio
async def test_delete_todo(async_client, test_user, auth_headers):
    create_resp = await async_client.post(
        "/api/v1/todos", headers=auth_headers, json={"title": "Delete me"}
    )
    todo_id = create_resp.json()["data"]["id"]
    resp = await async_client.delete(f"/api/v1/todos/{todo_id}", headers=auth_headers)
    assert resp.status_code == 200
    resp = await async_client.get(f"/api/v1/todos/{todo_id}", headers=auth_headers)
    assert resp.status_code == 404

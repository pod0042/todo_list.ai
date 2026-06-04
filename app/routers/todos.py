import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.common import ApiResponse, PaginatedResponse
from app.schemas.todo import TodoCreate, TodoUpdate, TodoResponse
from app.services.todo import list_todos, get_todo, create_todo, update_todo, delete_todo

router = APIRouter(prefix="/api/v1/todos", tags=["todos"])


@router.get("", response_model=ApiResponse[PaginatedResponse[TodoResponse]])
async def get_todos(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    completed: bool | None = None,
    category: str | None = None,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    items, total = await list_todos(db, user.id, page, page_size, completed, category)
    return ApiResponse(
        data=PaginatedResponse(
            items=[TodoResponse.model_validate(t) for t in items],
            total=total,
            page=page,
            page_size=page_size,
        )
    )


@router.post("", response_model=ApiResponse[TodoResponse], status_code=status.HTTP_201_CREATED)
async def create(
    data: TodoCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    todo = await create_todo(db, user.id, data)
    return ApiResponse(data=TodoResponse.model_validate(todo))


@router.get("/{todo_id}", response_model=ApiResponse[TodoResponse])
async def get(
    todo_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    todo = await get_todo(db, user.id, todo_id)
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return ApiResponse(data=TodoResponse.model_validate(todo))


@router.put("/{todo_id}", response_model=ApiResponse[TodoResponse])
async def update(
    todo_id: uuid.UUID,
    data: TodoUpdate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    todo = await update_todo(db, user.id, todo_id, data)
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return ApiResponse(data=TodoResponse.model_validate(todo))


@router.delete("/{todo_id}", response_model=ApiResponse[None])
async def delete(
    todo_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    ok = await delete_todo(db, user.id, todo_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return ApiResponse()

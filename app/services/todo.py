import uuid
from datetime import datetime, timezone

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.todo import Todo
from app.schemas.todo import TodoCreate, TodoUpdate


async def list_todos(
    db: AsyncSession,
    user_id: uuid.UUID,
    page: int = 1,
    page_size: int = 20,
    completed: bool | None = None,
    category: str | None = None,
) -> tuple[list[Todo], int]:
    query = select(Todo).where(Todo.user_id == user_id)
    count_query = select(func.count()).select_from(Todo).where(Todo.user_id == user_id)

    if completed is not None:
        query = query.where(Todo.completed == completed)
        count_query = count_query.where(Todo.completed == completed)
    if category is not None:
        query = query.where(Todo.category == category)
        count_query = count_query.where(Todo.category == category)

    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    query = query.order_by(Todo.created_at.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    todos = list(result.scalars().all())

    return todos, total


async def get_todo(db: AsyncSession, user_id: uuid.UUID, todo_id: uuid.UUID) -> Todo | None:
    result = await db.execute(
        select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    )
    return result.scalar_one_or_none()


async def create_todo(db: AsyncSession, user_id: uuid.UUID, data: TodoCreate) -> Todo:
    todo = Todo(
        user_id=user_id,
        title=data.title,
        description=data.description,
        due_date=data.due_date,
    )
    db.add(todo)
    await db.flush()
    return todo


async def update_todo(
    db: AsyncSession, user_id: uuid.UUID, todo_id: uuid.UUID, data: TodoUpdate
) -> Todo | None:
    todo = await get_todo(db, user_id, todo_id)
    if todo is None:
        return None

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(todo, field, value)
    todo.updated_at = datetime.now(timezone.utc)
    await db.flush()
    return todo


async def delete_todo(db: AsyncSession, user_id: uuid.UUID, todo_id: uuid.UUID) -> bool:
    todo = await get_todo(db, user_id, todo_id)
    if todo is None:
        return False
    await db.delete(todo)
    await db.flush()
    return True

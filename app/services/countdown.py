import uuid
from datetime import datetime, timezone

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.countdown import Countdown
from app.models.todo import Todo
from app.models.calendar_event import CalendarEvent
from app.schemas.countdown import CountdownCreate


def _remaining_seconds(target: datetime) -> float:
    if target.tzinfo is None:
        target = target.replace(tzinfo=timezone.utc)
    return max(0, (target - datetime.now(timezone.utc)).total_seconds())


async def list_countdowns(
    db: AsyncSession, user_id: uuid.UUID, page: int = 1, page_size: int = 20
) -> tuple[list[Countdown], int]:
    count_query = (
        select(func.count()).select_from(Countdown).where(Countdown.user_id == user_id)
    )
    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    query = (
        select(Countdown)
        .where(Countdown.user_id == user_id)
        .order_by(Countdown.target_time.asc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    result = await db.execute(query)
    countdowns = list(result.scalars().all())
    return countdowns, total


async def create_countdown(
    db: AsyncSession, user_id: uuid.UUID, data: CountdownCreate
) -> Countdown:
    cd = Countdown(
        user_id=user_id,
        title=data.title,
        target_time=data.target_time,
        note=data.note,
    )
    db.add(cd)
    await db.flush()
    return cd


async def get_countdown(
    db: AsyncSession, user_id: uuid.UUID, countdown_id: uuid.UUID
) -> Countdown | None:
    result = await db.execute(
        select(Countdown).where(
            Countdown.id == countdown_id, Countdown.user_id == user_id
        )
    )
    return result.scalar_one_or_none()


async def delete_countdown(
    db: AsyncSession, user_id: uuid.UUID, countdown_id: uuid.UUID
) -> bool:
    cd = await get_countdown(db, user_id, countdown_id)
    if cd is None:
        return False
    await db.delete(cd)
    await db.flush()
    return True


async def get_todo_countdown(
    db: AsyncSession, user_id: uuid.UUID, todo_id: uuid.UUID
) -> float | None:
    result = await db.execute(
        select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    )
    todo = result.scalar_one_or_none()
    if todo is None or todo.due_date is None:
        return None
    return _remaining_seconds(todo.due_date)


async def get_event_countdown(
    db: AsyncSession, user_id: uuid.UUID, event_id: uuid.UUID
) -> float | None:
    result = await db.execute(
        select(CalendarEvent).where(
            CalendarEvent.id == event_id, CalendarEvent.user_id == user_id
        )
    )
    event = result.scalar_one_or_none()
    if event is None:
        return None
    return _remaining_seconds(event.start_time)

import uuid
from datetime import datetime

from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.calendar_event import CalendarEvent
from app.schemas.calendar_event import EventCreate, EventUpdate


async def list_events(
    db: AsyncSession,
    user_id: uuid.UUID,
    page: int = 1,
    page_size: int = 20,
    start_from: datetime | None = None,
    end_to: datetime | None = None,
) -> tuple[list[CalendarEvent], int]:
    conditions = [CalendarEvent.user_id == user_id]
    if start_from is not None:
        conditions.append(CalendarEvent.start_time >= start_from)
    if end_to is not None:
        conditions.append(CalendarEvent.start_time <= end_to)

    query = select(CalendarEvent).where(and_(*conditions))
    count_query = select(func.count()).select_from(CalendarEvent).where(and_(*conditions))

    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    query = query.order_by(CalendarEvent.start_time.asc())
    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    events = list(result.scalars().all())

    return events, total


async def get_event(
    db: AsyncSession, user_id: uuid.UUID, event_id: uuid.UUID
) -> CalendarEvent | None:
    result = await db.execute(
        select(CalendarEvent).where(
            CalendarEvent.id == event_id, CalendarEvent.user_id == user_id
        )
    )
    return result.scalar_one_or_none()


async def create_event(
    db: AsyncSession, user_id: uuid.UUID, data: EventCreate
) -> CalendarEvent:
    event = CalendarEvent(
        user_id=user_id,
        title=data.title,
        description=data.description,
        start_time=data.start_time,
        end_time=data.end_time,
        color=data.color,
        all_day=data.all_day,
    )
    db.add(event)
    await db.flush()
    return event


async def update_event(
    db: AsyncSession, user_id: uuid.UUID, event_id: uuid.UUID, data: EventUpdate
) -> CalendarEvent | None:
    event = await get_event(db, user_id, event_id)
    if event is None:
        return None

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(event, field, value)
    await db.flush()
    return event


async def delete_event(
    db: AsyncSession, user_id: uuid.UUID, event_id: uuid.UUID
) -> bool:
    event = await get_event(db, user_id, event_id)
    if event is None:
        return False
    await db.delete(event)
    await db.flush()
    return True

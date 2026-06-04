import uuid
from datetime import datetime, timezone

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.reminder import Reminder
from app.schemas.reminder import ReminderCreate, ReminderUpdate


async def list_reminders(
    db: AsyncSession,
    user_id: uuid.UUID,
    page: int = 1,
    page_size: int = 20,
    completed: bool | None = None,
) -> tuple[list[Reminder], int]:
    conditions = [Reminder.user_id == user_id]
    if completed is not None:
        conditions.append(Reminder.completed == completed)

    count_query = (
        select(func.count()).select_from(Reminder).where(*conditions)
    )
    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    query = (
        select(Reminder)
        .where(*conditions)
        .order_by(Reminder.remind_at.asc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    result = await db.execute(query)
    reminders = list(result.scalars().all())
    return reminders, total


async def create_reminder(
    db: AsyncSession, user_id: uuid.UUID, data: ReminderCreate
) -> Reminder:
    reminder = Reminder(
        user_id=user_id,
        title=data.title,
        remind_at=data.remind_at,
        todo_id=data.todo_id,
        event_id=data.event_id,
    )
    db.add(reminder)
    await db.flush()
    return reminder


async def get_reminder(
    db: AsyncSession, user_id: uuid.UUID, reminder_id: uuid.UUID
) -> Reminder | None:
    result = await db.execute(
        select(Reminder).where(
            Reminder.id == reminder_id, Reminder.user_id == user_id
        )
    )
    return result.scalar_one_or_none()


async def update_reminder(
    db: AsyncSession,
    user_id: uuid.UUID,
    reminder_id: uuid.UUID,
    data: ReminderUpdate,
) -> Reminder | None:
    reminder = await get_reminder(db, user_id, reminder_id)
    if reminder is None:
        return None

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(reminder, field, value)
    await db.flush()
    return reminder


async def delete_reminder(
    db: AsyncSession, user_id: uuid.UUID, reminder_id: uuid.UUID
) -> bool:
    reminder = await get_reminder(db, user_id, reminder_id)
    if reminder is None:
        return False
    await db.delete(reminder)
    await db.flush()
    return True

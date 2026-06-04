import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.common import ApiResponse, PaginatedResponse
from app.schemas.reminder import ReminderCreate, ReminderUpdate, ReminderResponse
from app.services.reminder import (
    list_reminders,
    create_reminder,
    get_reminder,
    update_reminder,
    delete_reminder,
)

router = APIRouter(prefix="/api/v1/reminders", tags=["reminders"])


@router.get("", response_model=ApiResponse[PaginatedResponse[ReminderResponse]])
async def get_reminders(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    completed: bool | None = None,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    items, total = await list_reminders(db, user.id, page, page_size, completed)
    return ApiResponse(
        data=PaginatedResponse(
            items=[ReminderResponse.model_validate(r) for r in items],
            total=total,
            page=page,
            page_size=page_size,
        )
    )


@router.post("", response_model=ApiResponse[ReminderResponse], status_code=status.HTTP_201_CREATED)
async def create(
    data: ReminderCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    reminder = await create_reminder(db, user.id, data)
    return ApiResponse(data=ReminderResponse.model_validate(reminder))


@router.get("/{reminder_id}", response_model=ApiResponse[ReminderResponse])
async def get(
    reminder_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    reminder = await get_reminder(db, user.id, reminder_id)
    if reminder is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Reminder not found"
        )
    return ApiResponse(data=ReminderResponse.model_validate(reminder))


@router.put("/{reminder_id}", response_model=ApiResponse[ReminderResponse])
async def update(
    reminder_id: uuid.UUID,
    data: ReminderUpdate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    reminder = await update_reminder(db, user.id, reminder_id, data)
    if reminder is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Reminder not found"
        )
    return ApiResponse(data=ReminderResponse.model_validate(reminder))


@router.delete("/{reminder_id}", response_model=ApiResponse[None])
async def delete(
    reminder_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    ok = await delete_reminder(db, user.id, reminder_id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Reminder not found"
        )
    return ApiResponse()

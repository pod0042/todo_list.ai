import uuid
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.calendar_event import EventCreate, EventUpdate, EventResponse
from app.schemas.common import ApiResponse, PaginatedResponse
from app.services.calendar import (
    list_events,
    get_event,
    create_event,
    update_event,
    delete_event,
)

router = APIRouter(prefix="/api/v1/events", tags=["events"])


@router.get("", response_model=ApiResponse[PaginatedResponse[EventResponse]])
async def get_events(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    start_from: datetime | None = None,
    end_to: datetime | None = None,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    items, total = await list_events(db, user.id, page, page_size, start_from, end_to)
    return ApiResponse(
        data=PaginatedResponse(
            items=[EventResponse.model_validate(e) for e in items],
            total=total,
            page=page,
            page_size=page_size,
        )
    )


@router.post("", response_model=ApiResponse[EventResponse], status_code=status.HTTP_201_CREATED)
async def create(
    data: EventCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    event = await create_event(db, user.id, data)
    return ApiResponse(data=EventResponse.model_validate(event))


@router.get("/{event_id}", response_model=ApiResponse[EventResponse])
async def get(
    event_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    event = await get_event(db, user.id, event_id)
    if event is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
    return ApiResponse(data=EventResponse.model_validate(event))


@router.put("/{event_id}", response_model=ApiResponse[EventResponse])
async def update(
    event_id: uuid.UUID,
    data: EventUpdate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    event = await update_event(db, user.id, event_id, data)
    if event is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
    return ApiResponse(data=EventResponse.model_validate(event))


@router.delete("/{event_id}", response_model=ApiResponse[None])
async def delete(
    event_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    ok = await delete_event(db, user.id, event_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
    return ApiResponse()

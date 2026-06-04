import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.common import ApiResponse, PaginatedResponse
from app.schemas.countdown import CountdownCreate, CountdownResponse
from app.services.countdown import (
    list_countdowns,
    create_countdown,
    get_countdown,
    delete_countdown,
    get_todo_countdown,
    get_event_countdown,
    _remaining_seconds,
)

router = APIRouter(prefix="/api/v1/countdowns", tags=["countdowns"])


@router.get("", response_model=ApiResponse[PaginatedResponse[CountdownResponse]])
async def get_countdowns(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    items, total = await list_countdowns(db, user.id, page, page_size)
    return ApiResponse(
        data=PaginatedResponse(
            items=[
                CountdownResponse(
                    **cd.__dict__,
                    remaining_seconds=_remaining_seconds(cd.target_time),
                )
                for cd in items
            ],
            total=total,
            page=page,
            page_size=page_size,
        )
    )


@router.post("", response_model=ApiResponse[CountdownResponse], status_code=status.HTTP_201_CREATED)
async def create(
    data: CountdownCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    cd = await create_countdown(db, user.id, data)
    return ApiResponse(
        data=CountdownResponse(
            **cd.__dict__,
            remaining_seconds=_remaining_seconds(cd.target_time),
        )
    )


@router.get("/{countdown_id}", response_model=ApiResponse[CountdownResponse])
async def get(
    countdown_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    cd = await get_countdown(db, user.id, countdown_id)
    if cd is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Countdown not found")
    return ApiResponse(
        data=CountdownResponse(
            **cd.__dict__,
            remaining_seconds=_remaining_seconds(cd.target_time),
        )
    )


@router.delete("/{countdown_id}", response_model=ApiResponse[None])
async def delete(
    countdown_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    ok = await delete_countdown(db, user.id, countdown_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Countdown not found")
    return ApiResponse()


@router.get("/todo/{todo_id}", response_model=ApiResponse[dict])
async def todo_countdown(
    todo_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    remaining = await get_todo_countdown(db, user.id, todo_id)
    if remaining is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or has no due date",
        )
    return ApiResponse(data={"remaining_seconds": remaining})


@router.get("/event/{event_id}", response_model=ApiResponse[dict])
async def event_countdown(
    event_id: uuid.UUID,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    remaining = await get_event_countdown(db, user.id, event_id)
    if remaining is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found",
        )
    return ApiResponse(data={"remaining_seconds": remaining})

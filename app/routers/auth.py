from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.common import ApiResponse
from app.schemas.user import CreateUserRequest, UserResponse, RotateKeyResponse
from app.services.auth import register_user, rotate_api_key

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])


@router.post("/register", response_model=ApiResponse[UserResponse], status_code=status.HTTP_201_CREATED)
async def register(data: CreateUserRequest, db: AsyncSession = Depends(get_db)):
    try:
        user, api_key = await register_user(db, data.username)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    return ApiResponse(
        data=UserResponse(
            id=user.id,
            username=user.username,
            api_key=api_key,
            created_at=user.created_at,
        )
    )


@router.post("/rotate-key", response_model=ApiResponse[RotateKeyResponse])
async def rotate(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    api_key = await rotate_api_key(db, user)
    return ApiResponse(data=RotateKeyResponse(api_key=api_key))

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.common import ApiResponse
from app.services.ai import classify_todo, suggest_todo

router = APIRouter(prefix="/api/v1/ai", tags=["ai"])


class ClassifyRequest(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None


class SuggestRequest(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None


@router.post("/classify", response_model=ApiResponse[dict])
async def classify(
    data: ClassifyRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if not settings.AI_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="AI API key not configured",
        )
    category = await classify_todo(data.title, data.description)
    return ApiResponse(data={"category": category})


@router.post("/suggest", response_model=ApiResponse[dict])
async def suggest(
    data: SuggestRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if not settings.AI_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="AI API key not configured",
        )
    suggestion = await suggest_todo(data.title, data.description)
    return ApiResponse(data={"suggestion": suggestion})

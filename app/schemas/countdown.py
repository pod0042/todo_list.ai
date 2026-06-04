import uuid
from datetime import datetime

from pydantic import BaseModel, Field


class CountdownCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    target_time: datetime
    note: str | None = None


class CountdownResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    title: str
    target_time: datetime
    note: str | None
    remaining_seconds: float
    created_at: datetime

    model_config = {"from_attributes": True}

import uuid
from datetime import datetime

from pydantic import BaseModel, Field


class ReminderCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    remind_at: datetime
    todo_id: uuid.UUID | None = None
    event_id: uuid.UUID | None = None


class ReminderUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    remind_at: datetime | None = None
    completed: bool | None = None


class ReminderResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    title: str
    remind_at: datetime
    todo_id: uuid.UUID | None
    event_id: uuid.UUID | None
    completed: bool
    created_at: datetime

    model_config = {"from_attributes": True}

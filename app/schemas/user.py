import uuid
from datetime import datetime

from pydantic import BaseModel, Field


class CreateUserRequest(BaseModel):
    username: str = Field(min_length=1, max_length=50)


class UserResponse(BaseModel):
    id: uuid.UUID
    username: str
    api_key: str
    created_at: datetime

    model_config = {"from_attributes": True}


class RotateKeyResponse(BaseModel):
    api_key: str

import hashlib
import uuid
from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.models.user import User


def _hash_key(key: str) -> str:
    return hashlib.sha256(key.encode()).hexdigest()


def _generate_api_key(user_id: uuid.UUID) -> str:
    expire = datetime.now(timezone.utc) + timedelta(days=settings.API_KEY_EXPIRE_DAYS)
    payload = {"sub": str(user_id), "exp": expire, "jti": uuid.uuid4().hex}
    return jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")


def verify_api_key(token: str) -> dict | None:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        return payload
    except JWTError:
        return None


async def register_user(db: AsyncSession, username: str) -> tuple[User, str]:
    result = await db.execute(select(User).where(User.username == username))
    if result.scalar_one_or_none():
        raise ValueError("Username already exists")

    user = User(id=uuid.uuid4(), username=username)
    api_key = _generate_api_key(user.id)
    user.api_key_hash = _hash_key(api_key)
    db.add(user)
    await db.flush()

    return user, api_key


async def rotate_api_key(db: AsyncSession, user: User) -> str:
    api_key = _generate_api_key(user.id)
    user.api_key_hash = _hash_key(api_key)
    await db.flush()
    return api_key

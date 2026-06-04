import asyncio
import uuid

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.database import Base, get_db
from app.main import app
from app.models.user import User
from app.services.auth import _generate_api_key, _hash_key

TEST_DATABASE_URL = "sqlite+aiosqlite://"


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="session")
async def engine():
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest_asyncio.fixture
async def session(engine) -> AsyncSession:
    factory = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with factory() as s:
        yield s


@pytest_asyncio.fixture
async def test_user(session: AsyncSession) -> tuple[User, str]:
    user = User(id=uuid.uuid4(), username=f"test_{uuid.uuid4().hex[:8]}")
    api_key = _generate_api_key(user.id)
    user.api_key_hash = _hash_key(api_key)
    session.add(user)
    await session.commit()
    return user, api_key


@pytest_asyncio.fixture
async def auth_headers(test_user) -> dict:
    _, api_key = test_user
    return {"Authorization": f"Bearer {api_key}"}


@pytest_asyncio.fixture
async def client(session: AsyncSession):
    async def override_get_db():
        yield session
    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def async_client(client) -> AsyncClient:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

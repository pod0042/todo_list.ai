from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./todo_list.db"

    # Auth
    SECRET_KEY: str = "change-me-to-a-random-secret-key"
    API_KEY_EXPIRE_DAYS: int = 365

    # AI
    AI_BASE_URL: str = "https://api.deepseek.com"
    AI_API_KEY: str = ""
    AI_MODEL: str = "deepseek-chat"


settings = Settings()

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    BOT_TOKEN: str
    DATABASE_URL: str  # postgresql+asyncpg://user:password@db:5432/dbname
    OPENROUTER_API_KEY: str
    WHITELIST_API_URL: str
    ALERT_CHAT_ID: int
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()

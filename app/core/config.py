
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "InsightFlow API"

    DATABASE_URL: str = (
        "postgresql+psycopg2://postgres:postgres@127.0.0.1:5432/insightflow"
    )

    SECRET_KEY: str = "change-this-secret-key"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()

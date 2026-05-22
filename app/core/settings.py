from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Product Search API"
    db_url: str = "sqlite:///./dev.db"
    redis_url: str = "redis://localhost:6379/0"

    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    openrouter_api_key: str = ""
    openrouter_model: str = "gpt-4o"

    model_config = SettingsConfigDict(extra="ignore", env_file=".env")


settings = Settings()  # type: ignore

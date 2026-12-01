from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    storage_port: int = 8001
    database_url: str = "postgresql://appuser:apppass@db:5432/appdb"
    db_timeout: float = 5.0
    log_level: str = "INFO"


settings = Settings()
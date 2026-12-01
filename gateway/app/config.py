from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    gateway_port: int = 8000
    storage_url: str = "http://storage:8001"
    storage_timeout: float = 3.0
    log_level: str = "INFO"


settings = Settings()
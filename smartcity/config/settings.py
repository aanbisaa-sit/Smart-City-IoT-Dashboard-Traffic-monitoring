"""Application settings."""
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    database_url: str = "postgresql://smartcity:smartcity@localhost:5432/smartcity"
    redis_url: str = "redis://localhost:6379/0"
    mqtt_broker_host: str = "localhost"
    mqtt_broker_port: int = 1883
    secret_key: str = "change-me"
    access_token_expire_minutes: int = 480
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()

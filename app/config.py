from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    nocodebackend_base_url: str = "https://openapi.nocodebackend.com"
    nocodebackend_api_key: str
    nocodebackend_instance: str
    secret_key: str
    allowed_origins: str = "http://localhost:3000"  # Mude para str
    cache_ttl_seconds: int = 60

    class Config:
        env_file = ".env"

settings = Settings()

# Converta a string em lista
def get_allowed_origins():
    if settings.allowed_origins:
        return [origin.strip() for origin in settings.allowed_origins.split(',')]
    return ["*"]
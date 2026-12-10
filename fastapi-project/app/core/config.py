from fastapi import FastAPI
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "PhotoFeed API"
    debug: bool = False

    imagekit_private_key: str
    imagekit_public_key: str
    imagekit_url: str

settings = Settings()
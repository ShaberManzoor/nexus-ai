from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "NexusAI"
    app_version: str = "0.1.0"
    app_description: str = "Enterprise AI Knowledge Platform"

    environment: Literal["development", "staging", "production", "test"] = "development"

    debug: bool = False

    model_config = SettingsConfigDict(
        env_prefix="NEXUS_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
    )

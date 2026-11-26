# =====================================================================
# config.py - one place for all settings.
# values come from environment variables (set by docker compose from .env file)
# =====================================================================

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Field names map env variables automatically: database_url -> DATABASE_URL
    # The default only applies if the env var is missing (e.g. running outside docker).
    database_url: str = "postgresql+psycopg://tcg:changeme@localhost:5432/tcg"

    # Also read a local .env file if present; ignore unrelated variables.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

#Create one shared instance that the rest of the app imports.
settings = Settings()
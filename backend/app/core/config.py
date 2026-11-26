
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Basic application settings
    app_name: str = "Pulse API"
    app_env: str = "development"
    debug: bool = True

    # Read the PostgreSQL connection URL from the .env file
    database_url: str

    # Configure how settings are loaded
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


# Create the settings object used by the rest of the application
settings = Settings()
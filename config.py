from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Automatically reads from environment or .env file (case-insensitive)
    app_name: str = "Agentic AI Playground"
    openai_api_key: SecretStr | None = None              
    anthropic_api_key: SecretStr | None = None
    openrouter_api_key: SecretStr | None = None
    use_openrouter: bool = False
    model: str = ""

    # Configuration for loading the environment variables
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"                # Ignores extra fields in the .env file
    )

# Instantiate the settings to load the data
settings = Settings()

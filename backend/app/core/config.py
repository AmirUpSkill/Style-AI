from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    A class to manage application settings and environment variables.
    Pydantic's BaseSettings will automatically read variables from a .env file.
    """
    # --- Application metadata ---
    PROJECT_NAME: str = "Style AI Backend"
    API_V1_STR: str = "/api/v1"

    # --- FireCrawl API Configuration ---
    FIRECRAWL_API_KEY: str

    # --- Database Configuration ---
    DATABASE_URL: str

    # --- Pydantic model configuration ---
    # This tells Pydantic to look for a .env file
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

# Create a single, globally accessible instance of the settings
settings = Settings()




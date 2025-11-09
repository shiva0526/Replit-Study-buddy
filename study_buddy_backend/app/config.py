from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    GEMINI_API_KEY: str  # <-- Change this
    YOUTUBE_API_KEY: str
    GOOGLE_SEARCH_API_KEY: str
    GOOGLE_CSE_ID: str
    
    # Remove OPENAI_API_KEY
    
    model_config = SettingsConfigDict(env_file=".env")

# Create a single instance to be imported by other files
settings = Settings()
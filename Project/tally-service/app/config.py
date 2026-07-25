from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    tally_connector_url: str = "http://localhost:9001"
    
    class Config:
        env_file = ".env"

settings = Settings()
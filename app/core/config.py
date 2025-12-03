
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "SaaS Boilerplate"
    
    # Database
    SQLALCHEMY_DATABASE_URI: str = "postgresql://admin:password@localhost:5434/saas_python_db"
    
    # Security
    SECRET_KEY: str = "YOUR_SECRET_KEY" # Should be changed in production
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        case_sensitive = True

settings = Settings()

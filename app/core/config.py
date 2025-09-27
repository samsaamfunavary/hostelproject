from typing import List, Union
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "Hostel Management System"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "A comprehensive hostel management system"
    API_V1_STR: str = "/api/v1"
    
    # Database Configuration
    DB_USER: str = "root"
    DB_PASSWORD: str = "12345678"
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_NAME: str = "hostel_project"
    DEBUG: bool = False
    
    # Constructed Database URL
    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        return f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    
    # Legacy support
    @property
    def DATABASE_URL(self) -> str:
        return self.SQLALCHEMY_DATABASE_URI
    
    # Security
    SECRET_KEY: str = "i1xc28H2Z7sG-cBSC23TVC2_g-qaakeWuTKpBai8ULQ"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 3000
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8080"]
    
    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()

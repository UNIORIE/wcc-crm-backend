from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # JWT
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Database（之後接 PostgreSQL 時填）
    DATABASE_URL: str = "postgresql://user:password@localhost/wcc_crm"
    
    class Config:
        env_file = ".env"

settings = Settings()
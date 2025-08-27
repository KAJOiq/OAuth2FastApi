from pydantic_settings import BaseSettings
from datetime import timedelta

class Settings(BaseSettings):
    SECRET_KEY: str = "CHANGE_ME"         
    ALGORITHM: str = "HS256"
    DB_URL: str = "sqlite:///./app.db"
    ACCESS_MIN: int = 30
    REFRESH_DAYS: int = 7
    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]

    @property
    def access_delta(self): return timedelta(minutes=self.ACCESS_MIN)
    @property
    def refresh_delta(self): return timedelta(days=self.REFRESH_DAYS)

    class Config:
        env_file = ".env"

settings = Settings()

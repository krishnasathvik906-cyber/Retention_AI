from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Intervention Wallet API"
    ENV: str = "development"
    DATABASE_URL: str = "sqlite:///./intervention_wallet.db"
    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:3000", "*"]
    AI_ARTIFACT_DIR: str = "../AI_and_ML/artifacts"

    class Config:
        env_file = ".env"


settings = Settings()

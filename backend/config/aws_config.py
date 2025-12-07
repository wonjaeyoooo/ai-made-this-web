# backend/config/aws_config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    AWS_REGION: str
    AWS_BEDROCK_MODEL_ID: str

    model_config = {"env_file": ".env"}  # 최신 pydantic-settings 문법

settings = Settings()
import boto3
from fastapi import APIRouter
from backend.config import aws_config
import json
router = APIRouter(prefix="/ai", tags=["ai"])

# Bedrock 클라이언트 (한 번만 생성)
bedrock_runtime = boto3.client(
    service_name="bedrock-runtime",
    region_name=aws_config.settings.AWS_REGION,
    aws_access_key_id=aws_config.settings.AWS_ACCESS_KEY_ID,
    aws_secret_access_key=aws_config.settings.AWS_SECRET_ACCESS_KEY,
)

@router.post("/generate")
async def generate_text(prompt: str):
    print(aws_config.settings.AWS_ACCESS_KEY_ID, aws_config.settings.AWS_SECRET_ACCESS_KEY)
    # 여기에 너의 AI 모델 호출 코드 넣으면 끝!
    fake_result = f"AI가 말하길: {prompt} 너무 좋네요!"
    return {"result": fake_result}
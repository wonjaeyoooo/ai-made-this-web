import boto3
from fastapi import APIRouter, HTTPException
from backend.config import aws_config
router = APIRouter(prefix="/ai", tags=["ai"])

@router.post("/generate")
async def generate_text(prompt: str):
    # AWS 인증 정보 (환경변수나 config에서 가져오기)
    session = boto3.Session(
        aws_access_key_id=aws_config.settings.AWS_ACCESS_KEY_ID,
        aws_secret_access_key=aws_config.settings.AWS_SECRET_ACCESS_KEY,
        region_name="ap-northeast-1"  # 반드시 도쿄 리전
    )

    client = session.client("bedrock-runtime")

    # 메시지 구성
    messages = [
        {
            "role": "user",
            "content": [{"text": prompt}]
        }
    ]

    try:
        response = client.converse(
            modelId="apac.amazon.nova-pro-v1:0",  # ← 이게 핵심! (Tokyo에서 작동하는 ID)
            messages=messages,
            inferenceConfig={
                "maxTokens": 512,
                "temperature": 0.7,
                "topP": 0.9,
                "stopSequences": []
            }
        )

        # 응답 텍스트 추출
        output_text = response["output"]["message"]["content"][0]["text"]

        # 사용량 정보 (선택사항)
        usage = response.get("usage", {})

        return {
            "result": output_text,
            "usage": {
                "input_tokens": usage.get("inputTokens"),
                "output_tokens": usage.get("outputTokens"),
                "total_tokens": usage.get("totalTokens")
            }
        }

    except client.exceptions.ValidationException as e:
        raise HTTPException(status_code=400, detail=f"모델 호출 오류: {str(e)} (모델 ID나 권한 확인)")
    except client.exceptions.AccessDeniedException as e:
        raise HTTPException(status_code=403, detail="Bedrock 모델 접근 권한이 없습니다. 콘솔에서 Nova Pro 승인해주세요.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"예기치 못한 오류: {str(e)}")

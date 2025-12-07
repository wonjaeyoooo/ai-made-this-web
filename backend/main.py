# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# 모든 라우터 한 줄씩만 임포트!
from routers.health import router as health_router
from routers.ai_generate import router as ai_router

app = FastAPI(title="backend", version="0.1")

# CORS (프론트 어디서든 호출 가능)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # 해커톤 끝나고 배포할 때만 바꾸세요
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록 (추가할 때마다 한 줄만 더!)
app.include_router(health_router)
app.include_router(ai_router)

# (옵션) 프론트엔드 정적 파일 서빙
app.mount("/index", StaticFiles(directory="../frontend", html=True), name="index")

# 루트로 들어오면 프론트 index.html 보여주기
@app.get("/")
async def root():
    return {"message": "백엔드 살아있음! 프론트는 /index 으로 오세요"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
```markdown
# AI Made This Web

이 프로젝트는 Python FastAPI를 기반으로 하는 백엔드와 HTML/CSS/JS로 구성된 프론트엔드를 포함하는 웹 애플리케이션입니다. AI 모델 생성 및 서빙 기능을 포함하고 있습니다.

## 📂 프로젝트 구조 (Project Structure)

text
ai-made-this-web/
├── .venv/                   # Python 가상 환경 (Virtual Environment)
├── backend/                 # 백엔드 소스 코드
│   ├── config/              # 설정 파일
│   │   └── aws_config.py    # AWS 관련 설정
│   ├── models/              # 데이터 모델 (Schema)
│   ├── routers/             # API 라우터 (Endpoints)
│   │   ├── ai_generate.py   # AI 생성 관련 API
│   │   └── health.py        # 헬스 체크 API
│   ├── .env                 # 환경 변수 파일
│   └── main.py              # FastAPI 진입점 (Entry Point)
├── frontend/                # 프론트엔드 정적 파일
│   ├── assets/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── main.js
│   ├── pages/
│   └── index.html           # 메인 페이지
└── README.md
```
## 🛠 개발 환경 (Environment)

- **Language:** Python 3.12.12
- **Environment Manager:** virtualenv

### 📦 설치된 라이브러리 (Dependencies)

주요 사용 패키지 목록입니다.

**Web Framework & Server:**
- `fastapi`: 웹 프레임워크
- `uvicorn`: ASGI 웹 서버

**AI & Data Science:**
- `gensim`: 토픽 모델링 및 자연어 처리
- `numpy`: 수치 데이터 처리
- `scipy`: 과학 기술 컴퓨팅

**Utilities & Cloud:**
- `boto3`: AWS Python SDK
- `requests`: HTTP 요청 라이브러리
- `click`: 커맨드라인 인터페이스 툴
- `wrapt`, `six`: 파이썬 호환성 및 데코레이터 유틸리티

## 🚀 설치 및 실행 방법 (Installation & Run)

### 1. 가상환경 활성화
프로젝트 루트에서 가상환경을 활성화합니다.
```
bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```
### 2. 패키지 설치
(requirements.txt가 있다면 설치, 없다면 위 라이브러리들을 설치해야 합니다)
```
bash
pip install fastapi uvicorn boto3 gensim numpy requests scipy
```
### 3. 환경 변수 설정
`backend/.env` 파일에 필요한 환경 변수가 설정되어 있는지 확인합니다. (AWS Key 등)

### 4. 서버 실행
백엔드 디렉토리 내의 `main.py`를 실행하여 서버를 시작합니다.
```
bash
# 방법 1: Python으로 직접 실행
python backend/main.py

# 방법 2: Uvicorn 명령어로 실행 (루트 기준)
uvicorn backend.main:app --reload
```
## 🔗 접속 주소

서버가 실행되면 아래 주소로 접속할 수 있습니다.

- **백엔드 루트 (API 상태 확인):** [http://localhost:8000/](http://localhost:8000/)
- **프론트엔드 페이지:** [http://localhost:8000/index](http://localhost:8000/index)
- **API 문서 (Swagger UI):** [http://localhost:8000/docs](http://localhost:8000/docs)

## ✨ 주요 기능

1. **API Endpoints**
   - `/health`: 서버 상태 확인
   - `/ai-generate`: AI 생성 기능 라우터 (예상)

2. **Static Files Serving**
   - `/index` 경로를 통해 `frontend` 폴더의 정적 리소스를 서빙합니다.
   - CORS 설정이 되어 있어 개발 편의성을 제공합니다 (`allow_origins=["*"]`).
```
# ai-made-this-web

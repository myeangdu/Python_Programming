---
title: 급식 리뷰 AI
emoji: 🍱
colorFrom: green
colorTo: yellow
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
---

# 급식 리뷰 AI

나이스 급식 조회, 리뷰 감정 분류, SQLite 저장을 제공하는 Gradio 앱입니다.
수업 예제: https://github.com/JavaTeacher/Python_Programming/tree/main/15_ai_text_project

## 로컬 실행

이 폴더에서 실행합니다.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
Copy-Item .env.example .env
.venv\Scripts\python app.py
```

실행 전에 `.env`에 `NEIS_API_KEY`를 입력합니다.
급식 리뷰용으로 학습한 모델의 Hugging Face 저장소 ID를 `REVIEW_MODEL_ID`에 설정하거나,
이 폴더의 `model/`에 모델 가중치, `config.json`, 토크나이저 파일을 넣습니다.
모델 가중치는 GitHub에 포함하지 않습니다. 수업 데이터가 있는 이 저장소에서
`python train_model.py`를 실행하면 `model/`에 모델이 생성됩니다.
학습 데이터는 `../14_ai/data/positive.json`, `negative.json`이며,
각 클래스의 5번째 문장마다 평가용으로 분리합니다. 평가는 `training_metrics.json`에 저장됩니다.
100개 예문으로 학습한 수업용 모델이므로 실제 리뷰에서는 오분류할 수 있습니다.
모델은 학습할 때 설정한 분류 이름을 그대로 표시합니다.

기존 Streamlit 화면은 `streamlit run app_streamlit.py`로 실행할 수 있습니다.
DB 폴더는 첫 실행 시 자동 생성됩니다. API 키, 모델 파일, 사용자 리뷰 DB는 커밋하지 않습니다.

## Hugging Face Spaces

1. Hugging Face에서 Gradio SDK를 선택해 Space를 만듭니다.
2. **이 폴더 안의 파일**을 Space의 최상위 경로에 업로드합니다.
   `README.md`, `requirements.txt`, `app.py`, 나머지 Python 모듈이 필요합니다.
3. Space Settings에서 `NEIS_API_KEY`를 Secret으로, `REVIEW_MODEL_ID`를 Variable로 설정합니다.
   비공개 모델이면 읽기 권한이 있는 `HF_TOKEN`도 Secret으로 설정합니다.
4. 빌드 후 급식을 조회하고 리뷰를 저장해 확인합니다.

학습한 모델까지 한 번에 올리려면 터미널에서 `hf auth login`으로 로그인한 뒤
`python deploy_space.py 계정이름/meal-review-ai`를 실행합니다.
이 스크립트는 실행 파일과 `model/`만 올리며 `.env`와 리뷰 DB는 제외합니다.
로컬 모델을 함께 올릴 때는 `REVIEW_MODEL_ID`를 비워둡니다.

GitHub에 올리는 것만으로 Space가 자동 배포되지는 않습니다.
Space 기본 디스크의 SQLite 데이터는 재시작·재빌드 시 사라질 수 있습니다.
공개 Space의 리뷰 목록은 방문자가 함께 볼 수 있으므로 개인정보를 입력하지 마세요.

공식 가이드: https://huggingface.co/docs/hub/spaces-sdks-gradio

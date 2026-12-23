# AI 모듈
# - 파인 튜닝한 모델로 급식 리뷰를 긍정 / 부정으로 분류

import os
from functools import lru_cache
from dotenv import load_dotenv
from transformers import pipeline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")
load_dotenv(os.path.join(BASE_DIR, ".env"))

# ===========================================================
#  1. 준비하기
#  - 모델을 처음 사용할 때 한 번만 불러오고 같은 객체를 재사용
# ===========================================================

@lru_cache(maxsize=1)
def get_classifier():
    model = os.getenv("REVIEW_MODEL_ID") or MODEL_DIR
    if model == MODEL_DIR and not os.path.isfile(os.path.join(MODEL_DIR, "config.json")):
        raise RuntimeError(
            "급식 리뷰 모델이 없습니다. model 폴더에 학습 모델을 넣거나 "
            "REVIEW_MODEL_ID에 Hugging Face 모델 저장소 ID를 설정하세요."
        )
    return pipeline("text-classification", model=model)


# ===========================================================
#  2. 리뷰 분류
#  - classify() : 리뷰 한 건을 분류해서 (분류, 확률) 로 돌려줌
# ===========================================================

def classify(text):
    result = get_classifier()(text, truncation=True, max_length=128)[0]
    return result["label"], result["score"]      # 예) ("긍정", 0.81)

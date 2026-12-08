# 고객센터 질문 분류하기 (Streamlit 웹 화면)

import os
import streamlit as st
from transformers import pipeline

# ===========================================================
#  1. 모델 불러오기
#  - ai.py 에서 파인 튜닝하고 저장한 고객센터 질문 분류 모델을 불러옴
# ===========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
save_dir = os.path.join(BASE_DIR, "model")


@st.cache_resource                                  # 모델을 한 번만 불러서 계속 재사용
def load_classifier():
    return pipeline("text-classification", model=save_dir)


# ===========================================================
#  2. 화면 만들기
# ===========================================================

st.title("🎧 고객센터 질문 분류기")
st.write("고객 질문을 입력하면 배송 / 환불 / 결제 / 제품 불량 중 어떤 문의인지 알려줘요.")

classifier = load_classifier()

question = st.text_input("고객 질문", placeholder="예) 주문한 택배가 사흘째 도착하지 않아요")

if st.button("분류하기"):
    question = question.strip()

    if not question:
        st.warning("질문 내용을 입력해 주세요.")
    else:
        with st.spinner("분류하는 중..."):
            results = classifier(question, top_k=None)      # [{'label': '배송', 'score': 0.59}, ...] 점수 높은 순

        best = results[0]                                   # 점수가 가장 높은 범주
        st.success(f"분류 결과 : **{best['label']}** ({best['score']:.0%})")

        # 범주별 확률 보여주기
        st.subheader("범주별 확률")
        for result in results:
            st.progress(result["score"], text=f"{result['label']}  {result['score']:.0%}")

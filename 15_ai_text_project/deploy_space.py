"""로그인 후 실행: python deploy_space.py 계정이름/meal-review-ai"""

import argparse
import tempfile
from pathlib import Path
from shutil import copy2, copytree

from huggingface_hub import HfApi, get_token

BASE_DIR = Path(__file__).resolve().parent
APP_FILES = ["app.py", "meal_api.py", "meal_db.py", "review_ai.py", "review_db.py",
             "README.md", "requirements.txt", "training_metrics.json"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo_id", help="Hugging Face 계정/Space 이름")
    args = parser.parse_args()
    if not get_token():
        parser.error("먼저 터미널에서 hf auth login 으로 로그인하세요.")
    if not (BASE_DIR / "model" / "model.safetensors").is_file():
        parser.error("먼저 python train_model.py 로 모델을 학습하세요.")
    api = HfApi()
    # 실행 파일과 모델만 임시 폴더로 복사하여 키와 리뷰 DB 업로드를 방지합니다.
    with tempfile.TemporaryDirectory() as tmp:
        for name in APP_FILES:
            copy2(BASE_DIR / name, Path(tmp) / name)
        copytree(BASE_DIR / "model", Path(tmp) / "model")
        api.create_repo(args.repo_id, repo_type="space", space_sdk="gradio", exist_ok=True)
        api.upload_folder(repo_id=args.repo_id, repo_type="space", folder_path=tmp,
                          commit_message="Deploy meal review app and trained model")
    print(f"https://huggingface.co/spaces/{args.repo_id}")


if __name__ == "__main__":
    main()

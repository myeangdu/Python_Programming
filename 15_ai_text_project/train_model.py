"""수업 예문으로 급식 리뷰 모델 학습: python train_model.py"""

import argparse
import json
from pathlib import Path

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer, set_seed

BASE_DIR = Path(__file__).resolve().parent
BASE_MODEL = "monologg/koelectra-small-v3-discriminator"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--epochs", type=int, default=30)
    parser.add_argument("--data-dir", type=Path, default=BASE_DIR.parent / "14_ai" / "data")
    args = parser.parse_args()
    if args.epochs < 1:
        parser.error("epochs must be positive")
    output = BASE_DIR / "model"
    if (output / "config.json").exists():
        parser.error("model already exists; move it before training again")
    set_seed(42)
    torch.set_num_threads(4)
    data = []
    for name, label in [("positive", 1), ("negative", 0)]:
        texts = json.loads((args.data_dir / f"{name}.json").read_text(encoding="utf-8-sig"))
        data.extend((text, label, i % 5 == 4) for i, text in enumerate(texts))
    train = [(t, y) for t, y, test in data if not test]
    test = [(t, y) for t, y, is_test in data if is_test]
    assert set(t for t, _ in train).isdisjoint(t for t, _ in test)
    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
    model = AutoModelForSequenceClassification.from_pretrained(
        BASE_MODEL, num_labels=2,
        id2label={0: "부정", 1: "긍정"}, label2id={"부정": 0, "긍정": 1},
    )

    def encode(rows):
        inputs = tokenizer([t for t, _ in rows], padding=True, truncation=True,
                           max_length=128, return_tensors="pt")
        return inputs, torch.tensor([y for _, y in rows])

    train_inputs, train_labels = encode(train)
    test_inputs, test_labels = encode(test)
    optimizer = torch.optim.AdamW(model.parameters(), lr=1e-4)
    print(f"train={len(train)} test={len(test)}", flush=True)
    for epoch in range(1, args.epochs + 1):
        model.train()
        optimizer.zero_grad()
        loss = model(**train_inputs, labels=train_labels).loss
        loss.backward()
        optimizer.step()
        print(f"epoch {epoch}/{args.epochs} loss={loss.item():.4f}", flush=True)
    model.eval()
    with torch.no_grad():
        predictions = model(**test_inputs).logits.argmax(dim=1)
        accuracy = (predictions == test_labels).float().mean().item()
    output.mkdir(parents=True, exist_ok=True)
    model.save_pretrained(output)
    tokenizer.save_pretrained(output)
    metrics = dict(base_model=BASE_MODEL, seed=42, epochs=args.epochs,
                   train_count=len(train), test_count=len(test), test_accuracy=accuracy)
    (BASE_DIR / "training_metrics.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"held-out accuracy={accuracy:.0%}; saved to {output}", flush=True)


if __name__ == "__main__":
    main()

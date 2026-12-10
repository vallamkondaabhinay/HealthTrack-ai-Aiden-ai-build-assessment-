"""Train and evaluate the symptom -> condition model.

Usage:  python -m ml.train
Model:  MultiLabelBinarizer (symptom presence vector) + MultinomialNB.
"""
import json
import random
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.preprocessing import MultiLabelBinarizer

from core.config import DATASET_PATH, METRICS_PATH, MODEL_PATH


def load_dataset(path: Path = DATASET_PATH) -> tuple[list[list[str]], list[str]]:
    df = pd.read_csv(path)
    X = [[s.strip() for s in row.split(";") if s.strip()] for row in df["symptoms"]]
    return X, df["condition"].tolist()


def _top_k_accuracy(model, features, y_true, k: int) -> float:
    proba = model.predict_proba(features)
    top_k = np.argsort(proba, axis=1)[:, ::-1][:, :k]
    hits = [y in model.classes_[idx] for y, idx in zip(y_true, top_k)]
    return float(np.mean(hits))


def evaluate(model, binarizer, X_test, y_test, seed: int = 42) -> dict:
    features = binarizer.transform(X_test)
    metrics = {
        "test_rows": len(y_test),
        "accuracy": float(model.score(features, y_test)),
        "top3_accuracy": _top_k_accuracy(model, features, y_test, 3),
    }
    # Robustness: a patient often reports only a couple of symptoms.
    rng = random.Random(seed)
    partial_X, partial_y = [], []
    for symptoms, label in zip(X_test, y_test):
        if len(symptoms) >= 3:
            partial_X.append(rng.sample(symptoms, 2))
            partial_y.append(label)
    partial_features = binarizer.transform(partial_X)
    metrics["partial_input_rows"] = len(partial_y)
    metrics["partial_input_top3_accuracy"] = _top_k_accuracy(
        model, partial_features, partial_y, 3
    )
    return metrics


def train(
    dataset_path: Path = DATASET_PATH,
    model_path: Path = MODEL_PATH,
    metrics_path: Path | None = METRICS_PATH,
    seed: int = 42,
) -> dict:
    X, y = load_dataset(dataset_path)
    binarizer = MultiLabelBinarizer()
    binarizer.fit(X)  # vocabulary from the full dataset

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=seed, stratify=y
    )
    holdout_model = MultinomialNB(alpha=1.0).fit(binarizer.transform(X_train), y_train)
    metrics = evaluate(holdout_model, binarizer, X_test, y_test, seed)
    metrics.update(
        train_rows=len(y_train),
        conditions=len(set(y)),
        symptoms=len(binarizer.classes_),
    )

    # Ship a model refit on all the data after evaluating on the hold-out split.
    final_model = MultinomialNB(alpha=1.0).fit(binarizer.transform(X), y)
    model_path = Path(model_path)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": final_model, "binarizer": binarizer, "metrics": metrics}, model_path)

    if metrics_path is not None:
        Path(metrics_path).write_text(json.dumps(metrics, indent=2) + "\n")
    return metrics


if __name__ == "__main__":
    print(json.dumps(train(), indent=2))

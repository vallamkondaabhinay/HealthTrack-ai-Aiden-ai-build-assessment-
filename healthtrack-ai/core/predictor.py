"""Loads the trained model and turns symptoms into ranked conditions."""
import logging
from dataclasses import dataclass
from pathlib import Path

import joblib
import numpy as np

from .config import MODEL_PATH, TOP_N
from .errors import PredictionError

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Prediction:
    condition: str
    confidence: float  # probability in [0, 1]


class Predictor:
    def __init__(self, model, binarizer):
        self._model = model
        self._binarizer = binarizer
        self._vocabulary = set(binarizer.classes_)

    @classmethod
    def load(cls, path: Path = MODEL_PATH) -> "Predictor":
        # NOTE: joblib uses pickle. Only load model files you trained yourself.
        try:
            artifact = joblib.load(path)
            return cls(artifact["model"], artifact["binarizer"])
        except Exception as exc:
            logger.exception("Could not load model from %s", path)
            raise PredictionError("Model could not be loaded") from exc

    @property
    def vocabulary(self) -> list[str]:
        return sorted(self._vocabulary)

    def predict(self, symptoms: list[str], top_n: int = TOP_N) -> list[Prediction]:
        known = [s for s in symptoms if s in self._vocabulary]
        if not known:
            raise PredictionError("None of the symptoms are known to the model")
        try:
            features = self._binarizer.transform([known])
            probabilities = self._model.predict_proba(features)[0]
            order = np.argsort(probabilities)[::-1][:top_n]
            return [
                Prediction(str(self._model.classes_[i]), float(probabilities[i]))
                for i in order
            ]
        except Exception as exc:
            logger.exception("Prediction failed")
            raise PredictionError("Prediction failed") from exc

"""Shared UI helpers."""
import logging

import streamlit as st

from core.config import MODEL_PATH
from core.errors import PredictionError
from core.predictor import Predictor

logger = logging.getLogger(__name__)


@st.cache_resource(show_spinner="Loading model...")
def get_predictor() -> Predictor:
    """Load the trained model, training it first if the file does not exist yet."""
    if not MODEL_PATH.exists():
        try:
            from ml.train import train

            train()
        except Exception as exc:
            logger.exception("Automatic training failed")
            raise PredictionError("Model could not be trained") from exc
    return Predictor.load()


def percent(confidence: float) -> str:
    return f"{confidence * 100:.1f}%"

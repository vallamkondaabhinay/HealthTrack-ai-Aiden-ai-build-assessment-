"""Use-case layer: validate input, run the model, return a result object."""
from dataclasses import dataclass, field
from typing import Callable, Iterable

from .errors import PredictionError
from .predictor import Prediction, Predictor
from .profile import DEFAULT_GENDER, PatientProfile, parse_profile
from .symptoms import parse_symptoms


@dataclass(frozen=True)
class AnalysisResult:
    symptoms: list[str]  # symptoms the model used
    ignored: list[str]  # valid-looking symptoms the model does not know
    predictions: list[Prediction]
    profile: PatientProfile = field(
        default_factory=lambda: PatientProfile(None, None, DEFAULT_GENDER)
    )


def analyze(
    selected: Iterable[str] | None,
    free_text: str | None,
    get_predictor: Callable[[], Predictor],
    name: str | None = None,
    age=None,
    gender: str | None = DEFAULT_GENDER,
) -> AnalysisResult:
    """Validate first (symptoms, then profile), then load the model lazily and predict.

    Raises ValidationError for bad input and PredictionError when the model
    cannot produce predictions.
    """
    symptoms = parse_symptoms(selected, free_text)
    profile = parse_profile(name, age, gender)
    predictor = get_predictor()
    vocabulary = set(predictor.vocabulary)
    recognised = [s for s in symptoms if s in vocabulary]
    ignored = [s for s in symptoms if s not in vocabulary]
    predictions = predictor.predict(recognised)
    if not predictions:
        raise PredictionError("Model returned no predictions")
    return AnalysisResult(recognised, ignored, predictions, profile)
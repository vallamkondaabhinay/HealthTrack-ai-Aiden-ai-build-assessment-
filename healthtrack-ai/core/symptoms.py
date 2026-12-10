"""Parsing, normalising and validating user-entered symptoms."""
import re
from typing import Iterable

from .config import (
    EMPTY_INPUT_MESSAGE,
    MAX_SYMPTOM_LENGTH,
    MAX_SYMPTOMS,
)
from .errors import ValidationError

# Small synonym map so common free-text phrasing reaches the model vocabulary.
SYNONYMS = {
    "high temperature": "fever",
    "temperature": "fever",
    "tired": "fatigue",
    "tiredness": "fatigue",
    "exhaustion": "fatigue",
    "stomach ache": "abdominal pain",
    "stomach pain": "abdominal pain",
    "tummy ache": "abdominal pain",
    "throwing up": "vomiting",
    "runny nose": "runny nose",
    "blocked nose": "runny nose",
    "throat pain": "sore throat",
    "difficulty breathing": "shortness of breath",
    "breathlessness": "shortness of breath",
    "dizzy": "dizziness",
    "achy": "body aches",
    "muscle aches": "body aches",
    "loose motions": "diarrhea",
    "diarrhoea": "diarrhea",
    "light sensitivity": "sensitivity to light",
}

_ALLOWED = re.compile(r"^[a-z][a-z \-']*$")
_SPLIT = re.compile(r"[,;\n]+")


def normalize(raw: str) -> str:
    """Lower-case, collapse whitespace and map known synonyms."""
    text = re.sub(r"\s+", " ", raw.strip().lower())
    return SYNONYMS.get(text, text)


def parse_symptoms(selected: Iterable[str] | None, free_text: str | None = "") -> list[str]:
    """Combine selected + free-text symptoms into a clean, de-duplicated list.

    Raises ValidationError if nothing was entered or the input is unsafe/too long.
    """
    candidates = list(selected or []) + _SPLIT.split(free_text or "")
    symptoms: list[str] = []
    for raw in candidates:
        if not raw or not raw.strip():
            continue
        symptom = normalize(raw)
        if len(symptom) > MAX_SYMPTOM_LENGTH:
            raise ValidationError(
                f"Each symptom must be {MAX_SYMPTOM_LENGTH} characters or fewer"
            )
        if not _ALLOWED.match(symptom):
            raise ValidationError(
                "Symptoms may only contain letters, spaces, hyphens and apostrophes"
            )
        if symptom not in symptoms:
            symptoms.append(symptom)

    if not symptoms:
        raise ValidationError(EMPTY_INPUT_MESSAGE)
    if len(symptoms) > MAX_SYMPTOMS:
        raise ValidationError(f"Please enter at most {MAX_SYMPTOMS} symptoms")
    return symptoms

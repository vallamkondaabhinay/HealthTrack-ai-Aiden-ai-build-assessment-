"""Central configuration: paths, limits and the user-facing messages."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = ROOT / "ml" / "data" / "symptoms.csv"
MODEL_PATH = ROOT / "ml" / "model.joblib"
METRICS_PATH = ROOT / "ml" / "metrics.json"
DB_PATH = Path(os.environ.get("HEALTHTRACK_DB", ROOT / "data" / "healthtrack.db"))

TOP_N = 5  # conditions returned per prediction (the requirement asks for >= 3)
MAX_SYMPTOMS = 20
MAX_SYMPTOM_LENGTH = 50
MAX_NAME_LENGTH = 60
MIN_AGE = 0
MAX_AGE = 120

# Exact messages required by the specification.
EMPTY_INPUT_MESSAGE = "Please enter at least one symptom"
PREDICTION_FAILED_MESSAGE = "Unable to predict conditions at this time"

DISCLAIMER = (
    "HealthTrack AI is a demo trained on a small **mock dataset**. It is not a "
    "medical device and does not give medical advice or a diagnosis. "
    "Please consult a qualified healthcare provider about your symptoms."
)
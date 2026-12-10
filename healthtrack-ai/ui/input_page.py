"""Page 1: symptom input form."""
import streamlit as st

from core.config import (
    DISCLAIMER,
    MAX_AGE,
    MAX_NAME_LENGTH,
    MIN_AGE,
    PREDICTION_FAILED_MESSAGE,
)
from core.errors import PredictionError, ValidationError
from core.profile import DEFAULT_GENDER, GENDER_OPTIONS
from core.service import analyze
from ui.common import get_predictor

st.title("🩺 HealthTrack AI")
st.write("Tell us what you are experiencing and get possible conditions to discuss with your doctor.")
st.warning(DISCLAIMER)

try:
    options = get_predictor().vocabulary
except PredictionError:
    options = []  # free-text entry still works; the error surfaces on submit

with st.form("symptom_form"):
    col_name, col_age = st.columns(2)
    name = col_name.text_input("Name (optional)", max_chars=MAX_NAME_LENGTH)
    age = col_age.number_input(
        "Age (optional)", min_value=MIN_AGE, max_value=MAX_AGE, value=None, step=1,
        placeholder="e.g. 25",
    )
    gender = st.selectbox(
        "Gender", GENDER_OPTIONS, index=GENDER_OPTIONS.index(DEFAULT_GENDER)
    )
    selected = st.multiselect("Select your symptoms", options=options, format_func=str.title)
    other = st.text_input(
        "Other symptoms (comma-separated)", placeholder="e.g. high temperature, stomach ache"
    )
    submitted = st.form_submit_button("Predict conditions", type="primary")

if submitted:
    try:
        st.session_state["analysis"] = analyze(selected, other, get_predictor, name, age, gender)
        st.session_state.pop("saved_id", None)
    except ValidationError as exc:
        st.error(str(exc))
    except PredictionError:
        st.error(PREDICTION_FAILED_MESSAGE)
    else:
        st.switch_page("ui/results_page.py")
"""Page 2: predicted conditions with confidence scores + save option."""
import logging
import sqlite3

import streamlit as st

from core.config import DISCLAIMER
from core.storage import save_result
from ui.common import percent

logger = logging.getLogger(__name__)

st.title("📊 Results")
result = st.session_state.get("analysis")

if result is None:
    st.info("No results yet. Enter your symptoms first.")
    st.page_link("ui/input_page.py", label="Go to symptom form", icon="🩺")
    st.stop()

profile = result.profile
details = [
    profile.name or "Anonymous",
    f"{profile.age} years" if profile.age is not None else None,
    profile.gender,
]
st.write("**Patient:** " + " | ".join(d for d in details if d))
st.write("**Symptoms used:** " + ", ".join(s.title() for s in result.symptoms))
if result.ignored:
    st.warning(
        "Not recognised by the model (ignored): " + ", ".join(s.title() for s in result.ignored)
    )

st.subheader("Possible conditions")
for prediction in result.predictions:
    st.progress(
        min(max(prediction.confidence, 0.0), 1.0),
        text=f"{prediction.condition} - {percent(prediction.confidence)}",
    )

if "saved_id" in st.session_state:
    st.success(f"Results saved (#{st.session_state['saved_id']}). See the 'Saved results' page.")
elif st.button("💾 Save results"):
    try:
        st.session_state["saved_id"] = save_result(result)
        st.rerun()
    except (sqlite3.Error, OSError):
        logger.exception("Saving results failed")
        st.error("Could not save results. Please try again.")

st.caption(DISCLAIMER)
st.page_link("ui/input_page.py", label="Check different symptoms", icon="🩺")
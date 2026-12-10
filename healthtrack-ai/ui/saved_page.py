"""Page 3: previously saved results."""
import logging
import sqlite3

import streamlit as st

from core.storage import list_results
from ui.common import percent

logger = logging.getLogger(__name__)

st.title("💾 Saved results")

try:
    saved = list_results()
except (sqlite3.Error, OSError):
    logger.exception("Loading saved results failed")
    st.error("Could not load saved results.")
    st.stop()

if not saved:
    st.info("Nothing saved yet.")
for item in saved:
    top = item.predictions[0]
    with st.expander(f"#{item.id} - {item.created_at} - top: {top['condition']}"):
        details = [
            item.name or "Anonymous",
            f"{item.age} years" if item.age is not None else None,
            item.gender,
        ]
        st.write("**Patient:** " + " | ".join(d for d in details if d))
        st.write("**Symptoms:** " + ", ".join(s.title() for s in item.symptoms))
        for p in item.predictions:
            st.write(f"- {p['condition']}: {percent(p['confidence'])}")
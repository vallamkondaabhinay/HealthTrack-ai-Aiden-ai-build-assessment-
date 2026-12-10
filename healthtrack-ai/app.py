"""Streamlit entrypoint: run with `streamlit run app.py`."""
import logging

import streamlit as st

logging.basicConfig(level=logging.INFO)

st.set_page_config(page_title="HealthTrack AI", page_icon="🩺", layout="centered")

pages = [
    st.Page("ui/input_page.py", title="Check symptoms", icon="🩺", default=True),
    st.Page("ui/results_page.py", title="Results", icon="📊"),
    st.Page("ui/saved_page.py", title="Saved results", icon="💾"),
]
st.navigation(pages).run()

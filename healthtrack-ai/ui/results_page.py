
"""Page 2: predicted conditions with confidence scores + save option."""

import logging
import sqlite3

import streamlit as st
import streamlit.components.v1 as components

from core.config import DISCLAIMER
from core.storage import save_result
from ui.common import percent

logger = logging.getLogger(__name__)


def render_gauge(confidence):
    """Render a multicolour semicircular confidence gauge."""

    confidence = min(max(float(confidence), 0.0), 1.0)

    colors = [
        "#16A34A",  # Green
        "#EAB308",  # Yellow
        "#F97316",  # Orange
        "#EF4444",  # Red
    ]

    paths = [
        "M 20 100 A 80 80 0 0 1 43.43 43.43",
        "M 43.43 43.43 A 80 80 0 0 1 100 20",
        "M 100 20 A 80 80 0 0 1 156.57 43.43",
        "M 156.57 43.43 A 80 80 0 0 1 180 100",
    ]

    segments = "".join(
        f'<path d="{path}" fill="none" '
        f'stroke="{color}" stroke-width="12" '
        f'stroke-linecap="butt"/>'
        for path, color in zip(paths, colors)
    )

    gauge_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            html, body {{
                margin: 0;
                padding: 0;
                background: transparent;
                overflow: hidden;
            }}

            .gauge {{
                width: 210px;
                max-width: 100%;
                margin: 0 auto;
            }}

            svg {{
                width: 100%;
                height: auto;
                display: block;
            }}

            .value {{
                font-family: Arial, sans-serif;
                font-size: 29px;
                font-weight: 600;
                fill: #262730;
            }}
        </style>
    </head>
    <body>
        <div class="gauge">
            <svg viewBox="0 0 200 120"
                 xmlns="http://www.w3.org/2000/svg">

                {segments}

                <text x="100"
                      y="94"
                      text-anchor="middle"
                      class="value">
                    {percent(confidence)}
                </text>

            </svg>
        </div>
    </body>
    </html>
    """

    components.html(
        gauge_html,
        height=130,
        scrolling=False
    )


# --------------------------------------------------
# RESULTS PAGE
# --------------------------------------------------

st.title("📊 Results")

result = st.session_state.get("analysis")

if result is None:
    st.info("No results yet. Enter your symptoms first.")
    st.page_link(
        "ui/input_page.py",
        label="Go to symptom form",
        icon="🩺"
    )
    st.stop()


# Patient details
profile = result.profile

details = [
    profile.name or "Anonymous",
    f"{profile.age} years" if profile.age is not None else None,
    profile.gender,
]

st.write(
    "**Patient:** " + " | ".join(d for d in details if d)
)

st.write(
    "**Symptoms used:** "
    + ", ".join(s.title() for s in result.symptoms)
)


# Ignored symptoms
if result.ignored:
    st.warning(
        "Not recognised by the model (ignored): "
        + ", ".join(s.title() for s in result.ignored)
    )


# --------------------------------------------------
# POSSIBLE CONDITIONS
# --------------------------------------------------

st.subheader("Possible conditions")

for prediction in result.predictions:

    st.markdown(f"**{prediction.condition}**")

    render_gauge(prediction.confidence)


# --------------------------------------------------
# SAVE RESULTS
# --------------------------------------------------

if "saved_id" in st.session_state:

    st.success(
        f"Results saved (#{st.session_state['saved_id']}). "
        "See the 'Saved results' page."
    )

elif st.button("💾 Save results"):

    try:
        st.session_state["saved_id"] = save_result(result)
        st.rerun()

    except (sqlite3.Error, OSError):
        logger.exception("Saving results failed")
        st.error(
            "Could not save results. Please try again."
        )


# --------------------------------------------------
# DISCLAIMER AND NAVIGATION
# --------------------------------------------------

st.caption(DISCLAIMER)

st.page_link(
    "ui/input_page.py",
    label="Check different symptoms",
    icon="🩺"
)

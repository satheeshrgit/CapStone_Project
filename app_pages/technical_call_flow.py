"""Streamlit page showing function-level calls across the support bot."""

from pathlib import Path

import streamlit as st


TECHNICAL_FLOW_HTML = (
    Path(__file__).resolve().parents[1] / "supportbot" / "technical_call_flow.html"
)

st.html(TECHNICAL_FLOW_HTML.read_text(encoding="utf-8"), width="stretch")

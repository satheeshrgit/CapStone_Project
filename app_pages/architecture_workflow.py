"""Streamlit page that displays the support-bot architecture workflow."""

from pathlib import Path

import streamlit as st


FLOW_HTML = Path(__file__).resolve().parents[1] / "supportbot" / "architecture-workflow.html"

st.html(FLOW_HTML.read_text(encoding="utf-8"), width="stretch")

"""Streamlit page showing the support bot's call graph topology."""

from pathlib import Path

import streamlit as st


CALL_GRAPH_TOPOLOGY_HTML = (
    Path(__file__).resolve().parents[1] / "supportbot" / "call_graph_topology.html"
)

st.html(CALL_GRAPH_TOPOLOGY_HTML.read_text(encoding="utf-8"), width="stretch")

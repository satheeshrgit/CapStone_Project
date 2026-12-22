"""
streamlit_app.py - The web app's entry point: loads settings and picks the page.

WHAT THIS FILE DOES
-------------------
Builds the chatbot's web app using Streamlit, a Python library that turns
a script into a web app. Start it with:

    streamlit run streamlit_app.py

The app has three pages, chosen with the menu at the top:
  - Customer chat   (app_pages/customer_chat.py)   : the chatbot customers use.
  - Manager console (app_pages/manager_console.py) : where managers approve
                                                     or reject support tickets.
  - Architecture Workflow (app_pages/architecture_workflow.py): a visual guide
                                                                 to request and safety.
  - Call Graph Topology (app_pages/call_graph_topology.py): Python function
                                                             calls across the app.

IMPORTANT STREAMLIT IDEA: every time the user clicks something or sends a
message, Streamlit re-runs this file (and then the current page) from top
to bottom. Anything that must survive between re-runs (like the chat
history) is kept in "st.session_state", a memory box that belongs to this
browser tab.
"""

from __future__ import annotations

import os

import streamlit as st
from dotenv import load_dotenv
from streamlit.errors import StreamlitSecretNotFoundError

from supportbot.observability import setup_telemetry

# Read private settings (such as HF_TOKEN) from the ".env" file in the project
# folder and make them available as environment variables. Values already set
# in the terminal take priority over the file. Streamlit deployment secrets
# fill in settings that are not already provided by the environment or .env.
load_dotenv()
try:
    deployment_secrets = st.secrets.to_dict()
except StreamlitSecretNotFoundError:
    deployment_secrets = {}

for setting in (
    "DATABASE_URL",
    "HF_TOKEN",
    "HF_MODEL",
    "LLM_PROVIDER",
    "OLLAMA_BASE_URL",
    "OLLAMA_MODEL",
    "OTEL_EXPORTER_OTLP_ENDPOINT",
    "OTEL_SERVICE_NAME",
    "MANAGER_PASSCODE",
    "TICKETS_DB_PATH",
):
    secret_value = deployment_secrets.get(setting)
    if isinstance(secret_value, str) and secret_value and not os.getenv(setting):
        os.environ[setting] = secret_value

# Switch on traces, metrics, and logs (see observability.py). This only does
# real work on the first run; later re-runs reuse the same setup.
setup_telemetry()

# Browser tab title and icon. Each page chooses its own width.
st.set_page_config(page_title="Northstar customer care", page_icon=":material/support_agent:")

page = st.navigation(
    [
        st.Page("app_pages/customer_chat.py", title="Customer chat", icon=":material/support_agent:", default=True),
        st.Page("app_pages/manager_console.py", title="Manager console", icon=":material/approval:"),
        st.Page("app_pages/architecture_workflow.py", title="Architecture Workflow", icon=":material/account_tree:"),
        st.Page("app_pages/call_graph_topology.py", title="Call Graph Topology", icon=":material/schema:"),
    ],
    position="top",
)
page.run()

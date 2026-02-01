import streamlit as st
from orchestrator.workflow import run_workflow

st.title("IntentNet – Proactive AI System")

if st.button("Run Intent Workflow"):
    result = run_workflow()
    st.json(result)

import streamlit as st
import json
import os

st.set_page_config(
    page_title="SmartLog",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 SmartLog")
st.subheader("ML-Based Log Anomaly Detection & Root Cause Analysis")

st.write(
    "SmartLog analyzes system logs, detects anomalous behavior "
    "using Isolation Forest, and generates RCA explanations using an LLM."
)

# Load RCA results
rca_path = "../data/rca_results.json"

if os.path.exists(rca_path):

    with open(rca_path, "r") as f:
        rca_results = json.load(f)

    st.success(f"{len(rca_results)} anomalous windows detected")

    st.divider()

    st.subheader("Detected Anomalies")

    for i, result in enumerate(rca_results, start=1):

        st.write(
            f"**Anomaly {i}:** "
            f"{result['window_start']} → {result['window_end']}"
        )

        st.write(
            f"Anomaly Score: `{result['anomaly_score']:.4f}`"
        )

        st.divider()

else:
    st.error("RCA results file not found.")
import streamlit as st
import requests

st.title("Store Intelligence Dashboard")

metrics = requests.get(
    "http://127.0.0.1:8000/stores/STORE_001/metrics"
).json()

st.metric(
    "Visitors",
    metrics["unique_visitors"]
)

st.metric(
    "Conversion %",
    metrics["conversion_rate"]
)
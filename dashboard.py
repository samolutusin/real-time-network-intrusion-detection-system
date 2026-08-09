from pathlib import Path
import json

import pandas as pd
import streamlit as st

from src.config import ALERT_LOG

st.set_page_config(
    page_title="ML Network IDS",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ Real-Time Network Intrusion Detection System")
st.caption("Random Forest • Passive Network Monitoring • Security Analytics")

if ALERT_LOG.exists():
    records = []
    with ALERT_LOG.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                records.append(json.loads(line))

    alerts = pd.DataFrame(records)
else:
    alerts = pd.DataFrame()

if alerts.empty:
    st.info("No attack alerts have been logged yet. Start the passive detector first.")
else:
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Alerts", len(alerts))
    c2.metric("Unique Sources", alerts["src_ip"].nunique())
    c3.metric("High Confidence", int((alerts["confidence"] >= 0.80).sum()))

    st.subheader("Recent Alerts")
    st.dataframe(alerts.tail(50), use_container_width=True)

    st.subheader("Alerts by Protocol")
    st.bar_chart(alerts["protocol"].value_counts())

    st.subheader("Alerts by Source")
    st.bar_chart(alerts["src_ip"].value_counts().head(10))

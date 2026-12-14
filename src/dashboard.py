
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests
from streamlit_autorefresh import st_autorefresh

# Deployed FastAPI URL
API_URL = "https://system-performance-monitor-api.onrender.com"

# Page configuration
st.set_page_config(
    page_title="System Performance Monitor",
    page_icon="💻",
    layout="wide"
)

# Refresh every 5 seconds
st_autorefresh(interval=5000, key="dashboard_refresh")


# API helper functions
def get_api_data(endpoint):
    response = requests.get(
        f"{API_URL}/{endpoint}",
        timeout=120
    )
    response.raise_for_status()
    return response.json()


def post_api_data(endpoint):
    response = requests.post(
        f"{API_URL}/{endpoint}",
        timeout=120
    )
    response.raise_for_status()
    return response.json()


# Dashboard heading
st.title("System Performance Monitoring Dashboard")
st.caption(
    "Live system metrics fetched from the deployed Render API. "
    "The hosted API currently monitors its Linux server."
)

# Fetch current metrics
try:
    metrics = get_api_data("metrics")
except requests.RequestException as error:
    st.error(f"Unable to fetch system metrics: {error}")
    st.stop()


# Current performance
st.subheader("Current System Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("CPU Usage", f"{metrics['cpu_usage_percent']}%")
col2.metric("Memory Usage", f"{metrics['memory_usage_percent']}%")
col3.metric("Disk Usage", f"{metrics['disk_usage_percent']}%")
col4.metric("Running Processes", metrics["process_count"])


# Performance alerts
st.subheader("Performance Alerts")

alerts = []

if metrics["cpu_usage_percent"] > 80:
    alerts.append("High CPU usage detected!")

if metrics["memory_usage_percent"] > 85:
    alerts.append("High memory usage detected!")

if metrics["disk_usage_percent"] > 90:
    alerts.append("High disk usage detected!")

if alerts:
    for alert in alerts:
        st.warning(alert)
else:
    st.success(
        "All monitored resource levels are within configured thresholds."
    )


# Resource details
st.subheader("System Resource Details")

col1, col2 = st.columns(2)

with col1:
    st.write("**Memory**")
    st.write(f"Used: {metrics['memory_used_gb']} GB")
    st.write(f"Total: {metrics['memory_total_gb']} GB")

with col2:
    st.write("**Disk**")
    st.write(f"Used: {metrics['disk_used_gb']} GB")
    st.write(f"Total: {metrics['disk_total_gb']} GB")


# Manually collect and save a snapshot
st.subheader("Data Collection")

if st.button("Collect and Save Metrics"):
    try:
        result = post_api_data("collect")
        st.success(result["message"])
        st.rerun()
    except requests.RequestException as error:
        st.error(f"Unable to save metrics: {error}")


# Historical performance
st.subheader("Historical Performance")

try:
    history_data = get_api_data("history?limit=100")
    records = history_data["history"]

    if records:
        df = pd.DataFrame(records)
        df["timestamp"] = pd.to_datetime(df["timestamp"])

        chart_data = df.sort_values("timestamp").set_index("timestamp")

        st.write("**CPU Usage Over Time**")
        st.line_chart(chart_data["cpu_usage"])

        st.write("**Memory Usage Over Time**")
        st.line_chart(chart_data["memory_usage"])

        st.write("**Recent Monitoring Records**")

        st.dataframe(
            df.sort_values("timestamp", ascending=False),
            use_container_width=True
        )

    else:
        st.info(
            "No historical records available. "
            "Use the Collect and Save Metrics button to create one."
        )

except requests.RequestException as error:
    st.error(f"Unable to fetch historical records: {error}")


# Running processes
st.subheader("Running Processes")

try:
    processes = get_api_data("processes")
    st.dataframe(pd.DataFrame(processes), use_container_width=True)

except requests.RequestException as error:
    st.error(f"Unable to fetch process information: {error}")

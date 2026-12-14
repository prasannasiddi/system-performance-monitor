
import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_autorefresh import st_autorefresh

# Allow imports from the src folder
sys.path.append(str(Path(__file__).resolve().parent))

from monitor import collect_system_metrics
from database import get_recent_metrics


# Page configuration
st.set_page_config(
    page_title="System Performance Monitor",
    page_icon="💻",
    layout="wide"
)

# Refresh dashboard every 5 seconds
st_autorefresh(interval=5000, key="dashboard_refresh")


# Dashboard heading
st.title("System Performance Monitoring Dashboard")
st.caption("Monitor CPU, memory, disk and running processes")


# Collect current system metrics
metrics = collect_system_metrics()


# Display current metrics
st.subheader("Current System Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "CPU Usage",
    f"{metrics['cpu_usage_percent']}%"
)

col2.metric(
    "Memory Usage",
    f"{metrics['memory_usage_percent']}%"
)

col3.metric(
    "Disk Usage",
    f"{metrics['disk_usage_percent']}%"
)

col4.metric(
    "Running Processes",
    metrics["process_count"]
)


# Performance Alerts
st.subheader("Performance Alerts")

alerts = []

if metrics["cpu_usage_percent"] > 80:
    alerts.append("High CPU usage detected!")

if metrics["memory_usage_percent"] > 85:
    alerts.append("High memory usage detected!")

if metrics["disk_usage_percent"] > 90:
    alerts.append("C: drive storage is critically high!")

if alerts:
    for alert in alerts:
        st.warning(alert)
else:
    st.success(
        "All monitored resource levels are within configured thresholds."
    )


# Additional memory and disk information
st.subheader("System Resource Details")

col1, col2 = st.columns(2)

with col1:
    st.write("**Memory**")
    st.write(f"Used: {metrics['memory_used_gb']} GB")
    st.write(f"Total: {metrics['memory_total_gb']} GB")

with col2:
    st.write("**Disk (C:)**")
    st.write(f"Used: {metrics['disk_used_gb']} GB")
    st.write(f"Total: {metrics['disk_total_gb']} GB")


# Retrieve historical records
st.subheader("Historical Performance")

records = get_recent_metrics(limit=100)

if records:

    df = pd.DataFrame(records)

    # Convert timestamp into datetime format
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # Display CPU and memory charts
    chart_data = df.sort_values("timestamp").set_index("timestamp")

    st.write("**CPU Usage Over Time**")
    st.line_chart(chart_data["cpu_usage"])

    st.write("**Memory Usage Over Time**")
    st.line_chart(chart_data["memory_usage"])

    # Display recent records
    st.subheader("Recent Monitoring Records")

    st.dataframe(
        df.sort_values("timestamp", ascending=False),
        use_container_width=True
    )

else:
    st.info("No historical monitoring records available yet.")

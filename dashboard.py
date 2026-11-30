import streamlit as st
import pandas as pd

CSV_FILE = "/home/divya/sentinellab/security_alerts.csv"
LOG_FILE = "/home/divya/sentinellab/logs/auth.log"

st.set_page_config(
    page_title="SentinelLab SOC Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SentinelLab SOC Dashboard")
st.caption("Security Monitoring | Threat Detection | Incident Investigation")

try:
    df = pd.read_csv(CSV_FILE)

    with open(LOG_FILE, "r") as file:
        log_lines = file.readlines()

    successful_logins = sum(
        1 for line in log_lines if "Accepted password" in line
    )

    total_failed = int(df["Failed Attempts"].sum())
    total_alerts = len(df)
    high_alerts = int((df["Severity"] == "HIGH").sum())
    medium_alerts = int((df["Severity"] == "MEDIUM").sum())
    low_alerts = int((df["Severity"] == "LOW").sum())

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Failed Logins", total_failed)
    col2.metric("Successful Logins", successful_logins)
    col3.metric("Total Alerts", total_alerts)
    col4.metric("HIGH Alerts", high_alerts)
    col5.metric("MEDIUM Alerts", medium_alerts)

    st.subheader("Alert Severity Summary")

    severity_data = pd.DataFrame({
        "Severity": ["HIGH", "MEDIUM", "LOW"],
        "Alerts": [high_alerts, medium_alerts, low_alerts]
    })

    st.bar_chart(severity_data.set_index("Severity"))

    st.subheader("Security Alert Details")
    st.dataframe(df, use_container_width=True)

    st.subheader("Suspicious IP Addresses")
    st.write(df["IP Address"].unique().tolist())

except FileNotFoundError:
    st.error("Required security file not found. Run main.py first.")
except Exception as error:
    st.error(f"Dashboard error: {error}")

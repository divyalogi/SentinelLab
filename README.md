# SentinelLab – SOC Monitoring & Threat Detection System

## Project Overview
SentinelLab is a Python-based home SOC simulation designed to analyze authentication logs, detect suspicious login patterns, classify security alerts, and provide incident response recommendations.

## Features
- Authentication log analysis
- Failed and successful login counting
- Suspicious IP address identification
- Brute-force-like activity detection
- HIGH, MEDIUM, and LOW alert classification
- Automated incident response recommendations
- Security report generation
- CSV alert export
- Streamlit SOC dashboard

## Technology Stack
- Python
- Pandas
- Streamlit
- Ubuntu Linux
- Git and GitHub

## Project Structure
- main.py – Log analysis and threat detection
- incident_response.py – Incident response recommendations
- dashboard.py – SOC dashboard
- logs/auth.log – Simulated authentication logs
- security_report.txt – Generated security report
- security_alerts.csv – Generated alert data

## How to Run
1. Activate the virtual environment:
   source venv/bin/activate
2. Run the security analysis:
   python3 main.py
3. Launch the dashboard:
   streamlit run dashboard.py

## Limitations
This project currently uses simulated authentication logs and predefined rule-based detection. It is an educational home SOC simulation, not a production security monitoring platform.

## Author
Divya Moorthy
## Dashboard Preview

![SentinelLab SOC Dashboard](sentinellab-dashboard.png)

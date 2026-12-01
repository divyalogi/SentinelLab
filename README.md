# 🛡️ SentinelLab – SOC Monitoring & Threat Detection System

A Python-based home SOC (Security Operations Center) simulation that analyzes Linux SSH authentication logs, detects suspicious login behavior, classifies alerts by severity, and recommends incident response actions, all visualized in a Streamlit dashboard.

![SentinelLab SOC Dashboard](sentinellab-dashboard.png)

---

## 📌 Overview

SentinelLab mimics the core workflow of a SOC analyst:

**Collect logs → Detect threats → Triage by severity → Investigate → Respond → Report**

It was built to practice log analysis, threat detection, and incident response fundamentals in a hands-on way.

## ✨ Features

- **Log analysis:** parses SSH authentication logs (`sshd` entries)
- **Login tracking:** counts failed and successful logins
- **Suspicious IP identification:** groups failed attempts by source IP
- **Brute-force-like activity detection:** flags IPs with repeated failed logins
- **Severity classification:** alerts rated HIGH, MEDIUM or LOW
- **Incident response recommendations:** suggested next steps for each alert
- **Report generation:** plain-text security report (`security_report.txt`)
- **CSV export:** alert data saved to `security_alerts.csv`
- **SOC dashboard:** Streamlit interface with key metrics and a severity summary

## 🔍 Sample Detection Output

Detection results from the included simulated log (`logs/auth.log`):

| IP Address   | Failed Attempts | Severity | Investigation                                  |
|--------------|-----------------|----------|------------------------------------------------|
| 192.168.1.50 | 6               | HIGH     | Possible brute-force attack detected.          |
| 10.0.0.15    | 1               | LOW      | A small number of failed login attempts detected. |

**Dashboard metrics:** 7 failed logins · 1 successful login · 2 total alerts · 1 HIGH · 0 MEDIUM

## 🧰 Technology Stack

| Area            | Tools                  |
|-----------------|------------------------|
| Language        | Python 3               |
| Data handling   | Pandas                 |
| Dashboard       | Streamlit              |
| Environment     | Ubuntu Linux (VirtualBox VM) |
| Version control | Git & GitHub           |

## 📁 Project Structure

```
SentinelLab/
├── main.py                  # Log analysis and threat detection
├── incident_response.py     # Incident response recommendations
├── dashboard.py             # Streamlit SOC dashboard
├── logs/
│   └── auth.log             # Simulated authentication logs
├── security_report.txt      # Generated security report
├── security_alerts.csv      # Generated alert data
├── sentinellab-dashboard.png# Dashboard screenshot
└── README.md
```

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/divyalogi/SentinelLab.git
cd SentinelLab

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install pandas streamlit

# 4. Run the security analysis
python3 main.py

# 5. Launch the dashboard
streamlit run dashboard.py
```

The dashboard opens at `http://localhost:8501`.

## 🎯 What I Learned

- How SSH authentication events appear in Linux logs
- How to recognize brute-force patterns (many failures from one source)
- Triage thinking: prioritizing alerts by severity
- Turning raw log data into metrics and a readable dashboard
- Documenting findings as a short incident report

## ⚠️ Limitations

This project uses simulated authentication logs and predefined rule-based detection. It is an educational home SOC simulation, **not** a production security monitoring platform.

## 🗺️ Roadmap

- [ ] Larger synthetic log dataset with normal traffic mixed in
- [ ] Time-window detection rules (e.g., 5+ failures within 2 minutes)
- [ ] Detect successful login after multiple failures (possible compromised account)
- [ ] Map alerts to MITRE ATT&CK (T1110 – Brute Force)
- [ ] Show source IPs and timestamps in the dashboard alert table
- [ ] Add `requirements.txt`

## 👩‍💻 Author

**Divya Moorthy**
GitHub: [@divyalogi](https://github.com/divyalogi)
## Dashboard Preview

![SentinelLab SOC Dashboard](sentinellab-dashboard.png)

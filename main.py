import csv
from incident_response import generate_response

LOG_FILE = "/home/divya/sentinellab/logs/auth.log"
REPORT_FILE = "/home/divya/sentinellab/security_report.txt"
CSV_FILE = "/home/divya/sentinellab/security_alerts.csv"

failed_logins = 0
successful_logins = 0
failed_ips = {}

with open(LOG_FILE, "r") as file:
    for line in file:
        parts = line.split()

        if "Failed password" in line:
            failed_logins += 1
            timestamp = " ".join(parts[0:3])
            username = parts[parts.index("for") + 1]
            ip_address = parts[parts.index("from") + 1]

            if username == "invalid":
                username = parts[parts.index("for") + 2]

            key = (ip_address, username)

            if key not in failed_ips:
                failed_ips[key] = {"count": 0, "timestamp": timestamp}

            failed_ips[key]["count"] += 1

        elif "Accepted password" in line:
            successful_logins += 1

report = [
    "================================",
    "       SENTINELLAB SOC",
    "================================",
    "SECURITY LOG ANALYSIS",
    "Failed logins: " + str(failed_logins),
    "Successful logins: " + str(successful_logins),
    "--------------------------------",
    "THREAT DETECTION AND ALERTS"
]

csv_rows = []

for (ip, username), details in failed_ips.items():
    count = details["count"]

    if count >= 5:
        severity = "HIGH"
        explanation = "Possible brute-force attack detected."
    elif count >= 3:
        severity = "MEDIUM"
        explanation = "Multiple failed login attempts detected."
    else:
        severity = "LOW"
        explanation = "A small number of failed login attempts detected."

    report.extend([
        "IP Address: " + ip,
        "Targeted Username: " + username,
        "Failed Attempts: " + str(count),
        "First Event Time: " + details["timestamp"],
        "Alert Severity: " + severity,
        "Investigation: " + explanation,
        "--------------------------------"
    ])

    csv_rows.append([
        ip, username, count, details["timestamp"], severity, explanation
    ])

    generate_response(severity, ip, username, count)

with open(REPORT_FILE, "w") as file:
    file.write("\n".join(report))

with open(CSV_FILE, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "IP Address", "Username", "Failed Attempts",
        "First Event Time", "Severity", "Investigation"
    ])
    writer.writerows(csv_rows)

print("\n".join(report))
print("\nSecurity report saved successfully!")
print("CSV alert report saved successfully!")
print("Text report:", REPORT_FILE)
print("CSV report:", CSV_FILE)

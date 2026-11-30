def generate_response(severity, ip_address, username, attempts):
    print("\n========== INCIDENT RESPONSE ==========")
    print("Suspicious IP:", ip_address)
    print("Targeted Username:", username)
    print("Failed Attempts:", attempts)
    print("Severity:", severity)

    if severity == "HIGH":
        print("\nRecommended Actions:")
        print("1. Investigate the source IP address.")
        print("2. Review authentication logs.")
        print("3. Check for successful logins from this IP.")
        print("4. Consider blocking the IP after verification.")
        print("5. Document the incident.")

    elif severity == "MEDIUM":
        print("\nRecommended Actions:")
        print("1. Review repeated failed login attempts.")
        print("2. Monitor the source IP address.")
        print("3. Check for unusual login activity.")

    else:
        print("\nRecommended Actions:")
        print("1. Record the failed login event.")
        print("2. Continue monitoring for repeated attempts.")

    print("======================================")

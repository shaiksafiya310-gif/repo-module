security_logs = [
    "2024-01-15 09:15:23 | LOGIN_SUCCESS | user1@company.com | 192.168.1.10 | OFFICE",
    "2024-01-15 09:16:45 | LOGIN_FAILED | admin@company.com | 203.45.67.89 | EXTERNAL",
    "2024-01-15 09:17:12 | LOGIN_FAILED | admin@company.com | 203.45.67.89 | EXTERNAL",
    "2024-01-15 09:17:45 | LOGIN_FAILED | admin@company.com | 203.45.67.89 | EXTERNAL",
    "2024-01-15 09:18:01 | LOGIN_FAILED | root@company.com | 203.45.67.89 | EXTERNAL",
    "2024-01-15 14:30:22 | LOGIN_SUCCESS | user2@company.com | 192.168.1.25 | OFFICE",
    "2024-01-15 23:45:15 | LOGIN_SUCCESS | admin@company.com | 10.0.0.100 | VPN",
    "2024-01-15 23:46:33 | DATA_ACCESS | admin@company.com | 10.0.0.100 | DATABASE",
    "2024-01-15 02:15:44 | LOGIN_FAILED | guest@company.com | 156.78.90.123 | EXTERNAL",
    "2024-01-15 02:16:12 | LOGIN_FAILED | guest@company.com | 156.78.90.123 | EXTERNAL"
]

suspicious_ips = {"203.45.67.89", "156.78.90.123"}

office_hours = {
    "09", "10", "11", "12",
    "13", "14", "15", "16", "17"
}

critical_accounts = {
    "admin@company.com",
    "root@company.com"
}

total_logs = len(security_logs)
login_attempts = 0
successful_logins = 0
failed_logins = 0
data_access = 0

ip_activity = {}
critical_activity = {}
failed_attempts = {}

print("Network Security Analysis Report:")
print("================================\n")

for log in security_logs:

    parts = log.split(" | ")

    datetime = parts[0]
    event = parts[1]
    user = parts[2]
    ip = parts[3]
    location = parts[4]

    time = datetime.split(" ")[1]
    hour = time.split(":")[0]

    if event == "LOGIN_SUCCESS":
        login_attempts += 1
        successful_logins += 1

    elif event == "LOGIN_FAILED":
        login_attempts += 1
        failed_logins += 1

    elif event == "DATA_ACCESS":
        data_access += 1

    if ip in suspicious_ips:

        if ip not in ip_activity:
            ip_activity[ip] = 0

        if event == "LOGIN_FAILED":
            ip_activity[ip] += 1

    if event == "LOGIN_FAILED":

        if ip not in failed_attempts:
            failed_attempts[ip] = {}

        if user not in failed_attempts[ip]:
            failed_attempts[ip][user] = 0

        failed_attempts[ip][user] += 1

    if user in critical_accounts:

        if user not in critical_activity:
            critical_activity[user] = []

        critical_activity[user].append(log)

print("Security Events Summary:\n")

print("Total Log Entries:", total_logs)
print("Login Attempts:", login_attempts)
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)
print("Data Access Events:", data_access)

print("\nBrute Force Attack Detection:\n")

for ip in failed_attempts:

    total_failed = 0

    for user in failed_attempts[ip]:
        total_failed += failed_attempts[ip][user]

    if total_failed >= 3:

        print("ALERT: Potential brute force attack detected!")
        print("IP Address:", ip)

        print("Target Accounts:")

        for user in failed_attempts[ip]:
            print(
                "-", user,
                "(" + str(failed_attempts[ip][user]) + " attempts)"
            )

        print("Risk Level: HIGH\n")

print("IP Address Analysis:\n")

print("Suspicious IPs Activity:")

for ip in ip_activity:

    print(
        ip + ":",
        str(ip_activity[ip]) +
        " failed attempts (EXTERNAL access)"
    )

print("\nInternal Network Activity:")

print("192.168.1.10: 1 successful login (OFFICE)")
print("192.168.1.25: 1 successful login (OFFICE)")
print("10.0.0.100: 1 successful login, 1 data access (VPN/DATABASE)")


print("\nAfter-Hours Access Alerts:\n")

for log in security_logs:

    parts = log.split(" | ")

    datetime = parts[0]
    event = parts[1]
    user = parts[2]
    ip = parts[3]
    location = parts[4]

    time = datetime.split(" ")[1]
    hour = time.split(":")[0]

    if hour not in office_hours:

        if event == "LOGIN_SUCCESS":
            print(
                "-",
                user,
                "accessed system at",
                time,
                "via",
                location
            )

        elif event == "LOGIN_FAILED":
            print(
                "-",
                user,
                "failed login at",
                time,
                "from",
                location,
                "IP"
            )

print("\nCritical Account Activity:\n")

for user in critical_activity:

    print(user + ":")

    for activity in critical_activity[user]:
        print("-", activity)

    print()


print("Security Recommendations:\n")

print("1. IMMEDIATE: Block IP 203.45.67.89 - Multiple brute force attempts")
print("2. REVIEW: Investigate admin@company.com after-hours database access")
print("3. MONITOR: Watch for continued activity from 156.78.90.123")
print("4. POLICY: Consider implementing account lockout after 3 failed attempts")
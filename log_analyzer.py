THRESHOLD = 3

ip_counts = {}

with open("auth.log", "r") as file:
    for line in file:
        if "Failed" in line:
            ip = line.strip().split()[-1]
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

print("=== Suspicious Activity Report ===")
flagged = False

for ip, count in ip_counts.items():
    if count >= THRESHOLD:
        print(f"ALERT: {ip} has {count} failed login attempts")
        flagged = True

if not flagged:
    print("No suspicious IPs detected.")

# Open the log file and read it
file = open("auth.log", "r")
lines = file.readlines()
file.close()

# This dictionary will store how many times each IP failed
failed_attempts = {}

# Go through every line in the log
for line in lines:
    if "Failed password" in line:
        # Extract the IP address (last word in the line)
        ip = line.split("from")[-1].strip()
        
        # Count the attempts per IP
        if ip in failed_attempts:
            failed_attempts[ip] += 1
        else:
            failed_attempts[ip] = 1

# Print the results
print("=== Failed Login Report ===")
for ip, count in failed_attempts.items():
    if count >= 3:
        print(f"🚨 ALERT! IP {ip} failed {count} times — possible brute force!")
    else:
        print(f"⚠️  IP {ip} failed {count} time(s) — watching...")
        
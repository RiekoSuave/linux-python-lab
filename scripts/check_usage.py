file_path = "data/server_usage.txt"

print("SERVER DISK USAGE REPORT")
print("========================")

total_usage = 0
server_count = 0
warning_count = 0
critical_count = 0

with open(file_path, "r") as file:
    for line in file:

        line = line.strip()

        server_name, usage = line.split(",")

        usage = int(usage)

        total_usage += usage
        server_count += 1

        if usage >= 90:
            print(f"CRITICAL: {server_name} is at {usage}% disk usage")
            critical_count += 1

        elif usage >= 80:
            print(f"WARNING: {server_name} is at {usage}% disk usage")
            warning_count += 1

        else:
            print(f"OK: {server_name} is at {usage}% disk usage")

average_usage = total_usage / server_count

print("========================")
print(f"Total Servers Checked: {server_count}")
print(f"Average Usage: {average_usage:.2f}%")
print(f"Warnings: {warning_count}")
print(f"Critical Alerts: {critical_count}")

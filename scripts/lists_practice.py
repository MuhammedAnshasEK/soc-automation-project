# List of suspecious IPs
suspecious_ips = ["192.168.1.50", "10.0.0.5", "172.16.0.10"]

print("🚨 Suspicious IPs:")
for ip in suspecious_ips:
    print(f"- {ip}")

# Add new IPs
suspecious_ips.append("8.8.8.8")

print(f"\nTotal suspecious IPs:a {len(suspecious_ips)}")
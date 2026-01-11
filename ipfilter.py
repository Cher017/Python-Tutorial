ip_addresses = [
    "192.168.1.10",
    "10.0.0.5",
    "172.16.0.15",
    "8.8.8.8",
    "8.8.4.4"
]

public_ips = [ip for ip in ip_addresses if not (
    ip.startswith("192.") or ip.startswith("10.") or ip.startswith("172."))]

print("Public IPs:", public_ips)
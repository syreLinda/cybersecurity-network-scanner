import socket

common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}

target = input("Enter the IP address to scan: ")

print("\nCybersecurity Network Scanner")
print("------------------------------")
print(f"Scanner: {target}")
print()

for port in range(1, 1025):
    sock =socket.socket(socket.AF_INET,socket.SOCK_STREAM)
sock.settimeout(0.1)

result = sock.connect_ex((target, port))

if result == 0:
    service = common_ports.get(port, "Unknown service")
    print(f"port {port}: OPEN - {service}")

    sock.close()

print("\nScan complete.")
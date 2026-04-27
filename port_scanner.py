import socket
from concurrent.futures import ThreadPoolExecutor

print("=== Advanced Port Scanner ===")

# Get user input
target = input("Enter target (IP or domain): ")

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("❌ Invalid host. Please enter a valid domain or IP.")
    exit()

start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

print(f"\n🔍 Scanning {target} ({target_ip}) from port {start_port} to {end_port}...\n")

# Common ports dictionary
common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target_ip, port))

        if result == 0:
            service = common_ports.get(port, "Unknown")
            print(f"[OPEN] Port {port} → {service}")

        s.close()
    except:
        pass

# Multithreading
with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port, range(start_port, end_port + 1))

print("\n✅ Scan completed.")
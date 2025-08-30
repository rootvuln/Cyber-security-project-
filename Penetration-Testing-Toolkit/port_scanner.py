import socket

def scan_ports(target, ports):
    print(f"\n🔎 Scanning ports on {target}...\n")
    for port in ports:
        try:
            sock = socket.socket()
            sock.settimeout(1)
            result = sock.connect_ex((target, port))
            if result == 0:
                print(f"✅ Port {port} is OPEN")
            else:
                print(f"❌ Port {port} is CLOSED")
            sock.close()
        except Exception as e:
            print(f"⚠️ Error scanning port {port}: {e}")

if __name__ == "__main__":
    target_ip = input("Enter target IP or domain: ")
    port_range = input("Enter ports to scan (e.g. 20-25): ")
    start_port, end_port = map(int, port_range.split("-"))
    ports_to_scan = range(start_port, end_port + 1)
    scan_ports(target_ip, ports_to_scan)
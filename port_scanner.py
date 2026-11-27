import socket

def scan_ports(target, ports):
    print(f"Scanning {target}...\n")
    for port in ports:
        # Create a new socket for each port
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        
        # connect_ex returns 0 if the port is open
        result = sock.connect_ex((target, port))
        if result == 0:
            print(f"Port {port}: OPEN ✅")
        else:
            print(f"Port {port}: CLOSED ❌")
        sock.close()

# Main program (Scanning local machine safely)
target_ip = "127.0.0.1"
common_ports = [21, 22, 80, 443, 3306, 8080]

print("--- Local Port Scanner ---")
scan_ports(target_ip, common_ports)

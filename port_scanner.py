import socket
import time

open_ports = []

def scan_port(target, port):
    try:
        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scanner.settimeout(0.5)

        result = scanner.connect_ex((target, port))

        if result == 0:
            print(f"[OPEN] Port {port}")
            open_ports.append(port)

        scanner.close()

    except:
        pass


def main():
    print("=== Python Port Scanner ===")

    target = input("Enter target IP or hostname: ")

    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))

    start_time = time.time()

    print(f"\nScanning {target}...\n")

    for port in range(start_port, end_port + 1):
        scan_port(target, port)

    end_time = time.time()

    print("\n=== Scan Summary ===")
    print(f"Ports scanned: {end_port - start_port + 1}")
    print(f"Open ports found: {len(open_ports)}")
    print(f"Time taken: {round(end_time - start_time, 2)} seconds")

    if open_ports:
        print("\nOpen Ports Found:")
        for port in open_ports:
            print(port)
    else:
        print("No open ports found.")


main()
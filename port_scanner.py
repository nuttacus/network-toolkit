"""
Simple Port Scanner
Scans common ports on a target host using TCP sockets.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import socket

COMMON_PORTS = {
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
    3389: "RDP",
}


def parse_ports(value):
    """Parse a comma-separated list of TCP ports."""
    try:
        ports = list(
            dict.fromkeys(int(port.strip()) for port in value.split(","))
        )
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "ports must be comma-separated integers"
        ) from exc

    if not ports or any(port < 1 or port > 65535 for port in ports):
        raise argparse.ArgumentTypeError("ports must be between 1 and 65535")
    return ports


def scan_port(target_ip, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        return sock.connect_ex((target_ip, port)) == 0


def scan_ports(target_host, ports=None, verbose=False):
    """Scan the requested TCP ports on the given host."""
    if ports is None:
        ports = list(COMMON_PORTS)

    try:
        target_ip = socket.gethostbyname(target_host)
    except socket.gaierror:
        print("Error: Hostname could not be resolved.")
        return

    print(f"\n[SCAN] Scanning Host: {target_host} ({target_ip})\n")

    with ThreadPoolExecutor(max_workers=min(32, len(ports))) as executor:
        results = executor.map(lambda port: scan_port(target_ip, port), ports)
        for port, is_open in zip(ports, results):
            if is_open:
                print(
                    f"Port {port} ({COMMON_PORTS.get(port, 'Unknown')}) "
                    "is OPEN"
                )
            elif verbose:
                print(
                    f"Port {port} ({COMMON_PORTS.get(port, 'Unknown')}) "
                    "is CLOSED or FILTERED"
                )


def main():
    parser = argparse.ArgumentParser(description="Scan TCP ports on a host.")
    parser.add_argument(
        "target",
        nargs="?",
        default="scanme.nmap.org",
        help="host to scan (default: scanme.nmap.org)",
    )
    parser.add_argument(
        "--ports",
        type=parse_ports,
        help="comma-separated TCP ports to scan (default: common ports)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="also print ports that are closed or filtered",
    )
    args = parser.parse_args()
    scan_ports(args.target, args.ports or list(COMMON_PORTS), args.verbose)


if __name__ == "__main__":
    main()

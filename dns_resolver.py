"""
DNS Resolver Tool
Simulates basic functionality of nslookup/dig using Python's socket module.
"""

import argparse
import socket


def resolve_domain(domain_name):
    """
    Resolves a domain name into IP addresses and routing information.

    Args:
        domain_name (str): The domain to resolve (e.g., "python.org")
    """

    try:
        print(f"\n🔍 Resolving domain: {domain_name}")

        # --- Get primary IP and aliases ---
        hostname, aliases, ip_addresses = socket.gethostbyname_ex(domain_name)

        print("\n📌 Basic Resolution (gethostbyname_ex):")
        print(f"Hostname: {hostname}")
        print(f"Aliases: {aliases if aliases else 'None'}")
        print(f"IPv4 Addresses: {ip_addresses}")

        # --- Get full routing info (IPv4 + IPv6) ---
        addr_info = socket.getaddrinfo(domain_name, None)

        ipv4_addresses = set()
        ipv6_addresses = set()

        for result in addr_info:
            family, _, _, _, sockaddr = result

            if family == socket.AF_INET:  # IPv4
                ipv4_addresses.add(sockaddr[0])
            elif family == socket.AF_INET6:  # IPv6
                ipv6_addresses.add(sockaddr[0])

        print("\n🌐 Detailed Routing Info (getaddrinfo):")
        ipv4_display = list(ipv4_addresses) if ipv4_addresses else "None"
        ipv6_display = list(ipv6_addresses) if ipv6_addresses else "None"
        print(f"IPv4 Addresses: {ipv4_display}")
        print(f"IPv6 Addresses: {ipv6_display}")

        reverse_ip = None
        if ip_addresses:
            reverse_ip = ip_addresses[0]
        elif ipv6_addresses:
            reverse_ip = next(iter(ipv6_addresses))

        if reverse_ip:
            try:
                reverse_result = socket.gethostbyaddr(reverse_ip)
                reverse_hostname, reverse_aliases, _ = reverse_result
                print(f"\n🔄 Reverse Lookup ({reverse_ip}):")
                print(f"Hostname: {reverse_hostname}")
                reverse_aliases_display = (
                    reverse_aliases if reverse_aliases else "None"
                )
                print(f"Aliases: {reverse_aliases_display}")
            except socket.herror as e:
                print(f"\n❌ Reverse lookup failed for {reverse_ip}.")
                print(f"Details: {e}")
        else:
            print(
                "\n❌ Reverse lookup unavailable: "
                "no IP addresses were resolved."
            )

    except socket.gaierror as e:
        print("\n❌ Error: Unable to resolve domain.")
        print("Possible causes:")
        print("- Domain does not exist")
        print("- No internet connection")
        print(f"Details: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Resolve a domain and perform a reverse DNS lookup."
    )
    parser.add_argument(
        "domain",
        nargs="?",
        help="domain name to resolve (prompted for if omitted)",
    )
    args = parser.parse_args()
    domain = args.domain or input("Enter a domain name (e.g., python.org): ")
    resolve_domain(domain.strip())


if __name__ == "__main__":
    main()

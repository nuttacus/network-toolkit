# Network Toolkit

Three small Python networking tools built with only the standard library (`socket`, `threading`).

> **Use responsibly.** Only scan hosts you own or have permission to test. The scanner defaults to `scanme.nmap.org`, a host its operators provide for scan testing.

## Tools

### Port scanner (`port_scanner.py`)
Checks TCP ports on a host and reports which are open. It scans in parallel with a thread pool (up to 32 ports at once) and waits 0.5 seconds per port. By default it checks 12 common ports (FTP, SSH, Telnet, SMTP, DNS, HTTP, POP3, NetBIOS, IMAP, HTTPS, SMB, RDP) and shows the service name beside each open port.

```
python port_scanner.py                        # scanme.nmap.org, common ports
python port_scanner.py 192.168.0.10           # a machine you own
python port_scanner.py example.com --ports 22,80,443
python port_scanner.py 127.0.0.1 --verbose    # also show closed or filtered ports
```

| Option | Meaning |
| --- | --- |
| `target` | Host name or IP to scan (default: `scanme.nmap.org`) |
| `--ports` | Comma-separated ports from 1 to 65535 (default: the common ports) |
| `--verbose` | Also print ports that are closed or filtered |

Invalid ports and unresolvable host names give a clear error message.

### DNS resolver (`dns_resolver.py`)
A simple `nslookup`-style companion to the port scanner. It accepts a domain on the command line or prompts for one, then prints the resolved hostname, aliases, IPv4 and IPv6 addresses, and a reverse lookup for one resolved address.

```
python dns_resolver.py                     # prompt for a domain
python dns_resolver.py example.com         # provide a domain directly
```

### Command server and client (`command_server.py`, `command_client.py`)
A custom newline-delimited text protocol over TCP. The server listens on `127.0.0.1:65434`, handles each client in a daemon thread, and rejects commands longer than 1024 bytes. It understands:

| Command | Reply |
| --- | --- |
| `TIME` | Current server time |
| `SYSINFO` | Server operating system |
| `UPPER <text>` | The text in uppercase |
| `QUIT` | Closes the connection |

Start the server in one terminal and the client in another:
```
python command_server.py
python command_client.py
```

## Requirements

Python 3.8 or newer. No packages to install.

## What I learned

TCP sockets, name resolution, designing a simple protocol, scanning in parallel with a thread pool, building a command-line interface with `argparse`, and handling several clients with threads.

## Next steps

- Accept port ranges such as `--ports 1-1024` in the scanner.
- Print a summary of how many ports were open.

Built by Chloe.

"""Command protocol client for DreamOS RPC."""

import socket


def start_command_client():
    HOST = "127.0.0.1"
    PORT = 65434

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            print(f"Connecting to {HOST}:{PORT}...")
            client_socket.connect((HOST, PORT))

            # Read welcome banner from the server
            welcome = client_socket.recv(1024).decode("utf-8")
            print(welcome.strip())

            while True:
                command = input("Enter command: ").strip()
                if not command:
                    continue

                client_socket.sendall(command.encode("utf-8") + b"\n")

                response = client_socket.recv(1024).decode("utf-8")
                print(response.strip())

                if command.upper() == "QUIT" or response.startswith(
                    "Error: command exceeds"
                ):
                    break

        except ConnectionRefusedError:
            print("Error: Connection refused. Is the command server running?")
        except Exception as e:
            print(f"Connection error: {e}")
        finally:
            print("Disconnected.")


if __name__ == "__main__":
    start_command_client()

"""Custom command protocol server implementation."""

import socket
import threading
import datetime
import platform

MAX_COMMAND_BYTES = 1024


class CommandTooLongError(Exception):
    """Raised when a client sends a command exceeding the protocol limit."""


def receive_command(client_socket):
    """Read one newline-terminated command, enforcing the byte limit."""
    command = bytearray()
    while True:
        data = client_socket.recv(1024)
        if not data:
            return None

        newline_index = data.find(b"\n")
        command.extend(data if newline_index == -1 else data[:newline_index])
        if len(command) > MAX_COMMAND_BYTES:
            raise CommandTooLongError
        if newline_index != -1:
            return bytes(command)


def handle_client(client_socket, address):
    """Handles communication with a single client."""
    print(f"[+] Client {address} connected.")

    # send welcome banner woth instructions
    welcome = (
        "Welcome to DreamOS RPC. Commands: TIME, SYSINFO, UPPER <text>, QUIT\n"
    )
    client_socket.sendall(welcome.encode("utf-8"))

    with client_socket:
        while True:
            try:
                data = receive_command(client_socket)
                if not data:
                    break

                # Decode and clean the string
                command = data.decode("utf-8").strip()
                response = ""

                # Command Router
                if command.upper() == "TIME":
                    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    response = f"Current server time: {now}\n"

                elif command.upper() == "SYSINFO":
                    os_info = platform.system() + " " + platform.release()
                    response = f"Server OS: {os_info}\n"

                elif command.upper().startswith("UPPER "):
                    text = command[6:].strip()
                    response = f"Result: {text.upper()}\n"

                elif command.upper() == "QUIT":
                    response = "Goodbye!\n"
                    client_socket.sendall(response.encode("utf-8"))
                    break

                else:
                    response = "Invalid command. Please try again.\n"

                # Send the response back to the client
                if command.upper() != "QUIT":
                    client_socket.sendall(response.encode("utf-8"))

            except CommandTooLongError:
                error = f"Error: command exceeds {MAX_COMMAND_BYTES} bytes.\n"
                client_socket.sendall(error.encode("utf-8"))
                break
            except Exception as e:
                print(f"[-] Error handling client {address}: {e}")
                break
    print(f"[-] Client {address} disconnected.")


def start_command_server():
    """Starts the command protocol server."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(("127.0.0.1", 65434))
    server_socket.listen()
    print("Command Protocol Server listening on port 65434")

    try:
        while True:
            client_socket, address = server_socket.accept()
            threading.Thread(
                target=handle_client,
                args=(client_socket, address),
                daemon=True,
            ).start()
    except KeyboardInterrupt:
        print("\n[!] Shutting down server.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    start_command_server()

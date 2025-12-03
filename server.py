"""
server.py
---------
A simple TCP socket server that listens for a connection
from a client, reads a message, and responds based on the
client's request.

Supported commands:
 - "hello" → returns a greeting
 - "time"  → returns the current server time
 - anything else → echoes the message

How to run:
1. Start the server:
       python3 server.py
2. Then run client.py in a separate terminal.
"""

import socket
import datetime

HOST = "127.0.0.1"   # Loopback address (local machine)
PORT = 65432         # Arbitrary non-privileged port


def handle_message(message: str) -> str:
    """Decides what response the server should send back."""
    message = message.lower().strip()

    if message == "hello":
        return "Server: Hello! Nice to meet you 👋"

    elif message == "time":
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"Server time is: {now}"

    else:
        return f"You said: {message}"


def main():
    """Starts the server and waits for client messages."""

    # Create TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen()

        print(f"[SERVER] Listening on {HOST}:{PORT} ...")

        # Accept a single client connection
        conn, addr = server_socket.accept()
        with conn:
            print(f"[SERVER] Connected to {addr}")

            # Receive data from client (max 2048 bytes)
            data = conn.recv(2048)

            if not data:
                print("[SERVER] No data received. Closing connection...")
                return

            client_message = data.decode()
            print(f"[SERVER] Received: {client_message}")

            # Compute response
            response = handle_message(client_message)

            # Send response back to client
            conn.sendall(response.encode())
            print("[SERVER] Response sent. Closing connection...")


if __name__ == "__main__":
    main()

"""
client.py
---------
A simple TCP client that connects to server.py running on
127.0.0.1:65432, sends a message, and prints the response.

How to run:
1. Start the server (python3 server.py)
2. Run the client:
       python3 client.py
"""

import socket

HOST = "127.0.0.1"   # Server location
PORT = 65432         # Must match server.py


def main():
    """Connects to the server and sends user input."""

    # Create TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:

        # Connect to server
        client_socket.connect((HOST, PORT))
        print("[CLIENT] Connected to server.")

        # Ask user for a message
        message = input("Enter a message (hello/time/anything): ")

        # Send it
        client_socket.sendall(message.encode())

        # Wait for server reply
        data = client_socket.recv(1024)

        print("[CLIENT] Server replied:")
        print(data.decode())


if __name__ == "__main__":
    main()

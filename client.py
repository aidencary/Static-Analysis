import os
import socket
import subprocess

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5000
TICKET_FILE = "auth_ticket.txt"


def run_anti_cheat():
    print("[Client] Launching anti-cheat...")
    result = subprocess.run(["python", "anti_cheat.py"])
    return result.returncode == 0


def has_valid_ticket():
    return os.path.exists(TICKET_FILE)


def connect():
    s = socket.socket()
    s.connect((SERVER_HOST, SERVER_PORT))
    s.sendall(b"HELLO")
    print("[Client] Connected to server")
    print("[Server]:", s.recv(1024).decode())
    s.close()


if __name__ == "__main__":
    if not run_anti_cheat():
        print("[Client] Anti-cheat failed. Cannot connect.")
        exit()

    if not has_valid_ticket():
        print("[Client] No valid ticket. Blocked.")
        exit()

    print("[Client] Anti-cheat passed. Connecting...")
    connect()

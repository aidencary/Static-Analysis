import socket

HOST = "127.0.0.1"
PORT = 5000

def main():
    s = socket.socket()
    s.bind((HOST, PORT))
    s.listen(5)
    print("[Server] Waiting for clients...")

    while True:
        conn, addr = s.accept()
        print("[Server] Client connected:", addr)

        msg = conn.recv(1024)
        if msg == b"HELLO":
            conn.sendall(b"Welcome, anti-cheat verified.")
        else:
            conn.sendall(b"Connection rejected.")
        conn.close()

if __name__ == "__main__":
    main()

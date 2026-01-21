import socket
import hashlib
import os

HOST = "127.0.0.1"
PORT = 5001

PASSWORD = "My name is Raju"

used_nonces = set()

def hash_response(password, nonce):
    data = password + nonce
    return hashlib.sha256(data.encode()).hexdigest()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)

    print("[Server v2] Waiting for connection...")

    conn, addr = server.accept()
    print(f"[Server v2] Connected from {addr}")

    username = conn.recv(1024).decode()
    print(f"[Server v2] Username received: {username}")

    nonce = os.urandom(8).hex()
    print(f"[Server v2] Sending nonce: {nonce}")
    conn.sendall(nonce.encode())

    response = conn.recv(1024).decode()
    print(f"[Server v2] Response received: {response}")

    if nonce in used_nonces:
        conn.sendall(b"REPLAY_DETECTED")
        print("[Server v2] Replay detected, nonce already used")
        conn.close()
        server.close()
        return

    expected = hash_response(PASSWORD, nonce)

    if response == expected:
        used_nonces.add(nonce)
        conn.sendall(b"AUTH_SUCCESS")
        print("[Server v2] Authentication successful, nonce marked used")
    else:
        conn.sendall(b"AUTH_FAILED")
        print("[Server v2] Authentication failed")

    conn.close()
    server.close()

if __name__ == "__main__":
    main()

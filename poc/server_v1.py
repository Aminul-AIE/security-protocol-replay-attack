import socket
import hashlib
import os

HOST = "127.0.0.1"
PORT = 5000

PASSWORD = "My name is Raju"  # hardcoded on purpose

def hash_response(password, challenge):
    data = password + challenge
    return hashlib.sha256(data.encode()).hexdigest()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)

    print("[Server v1] Waiting for connection...")

    conn, addr = server.accept()
    print(f"[Server v1] Connected from {addr}")

    username = conn.recv(1024).decode()
    print(f"[Server v1] Username received: {username}")

    challenge = "fixedchallenge"
    print(f"[Server v1] Sending challenge: {challenge}")
    conn.sendall(challenge.encode())


    response = conn.recv(1024).decode()
    print(f"[Server v1] Response received: {response}")

    expected = hash_response(PASSWORD, challenge)

    if response == expected:
        conn.sendall(b"AUTH_SUCCESS")
        print("[Server v1] Authentication successful")
    else:
        conn.sendall(b"AUTH_FAILED")
        print("[Server v1] Authentication failed")

    conn.close()
    server.close()

if __name__ == "__main__":
    main()

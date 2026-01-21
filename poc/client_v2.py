import socket
import hashlib

HOST = "127.0.0.1"
PORT = 5001

PASSWORD = "My name is Raju"

def hash_response(password, nonce):
    data = password + nonce
    return hashlib.sha256(data.encode()).hexdigest()

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    username = "Md Aminul Islam Raju"
    client.sendall(username.encode())

    nonce = client.recv(1024).decode()
    print(f"[Client v2] Nonce received: {nonce}")

    response = hash_response(PASSWORD, nonce)
    print(f"[Client v2] Sending response: {response}")

    with open("saved_response_v2.txt", "w") as f:
        f.write(response + "\n" + nonce)

    client.sendall(response.encode())

    result = client.recv(1024).decode()
    print(f"[Client v2] Server result: {result}")

    client.close()

if __name__ == "__main__":
    main()

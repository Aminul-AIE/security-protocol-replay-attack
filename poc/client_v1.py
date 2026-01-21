import socket
import hashlib

HOST = "127.0.0.1"
PORT = 5000

PASSWORD = "My name is Raju"

def hash_response(password, challenge):
    data = password + challenge
    return hashlib.sha256(data.encode()).hexdigest()

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    username = "Md Aminul Islam Raju"
    client.sendall(username.encode())

    challenge = client.recv(1024).decode()
    print(f"[Client v1] Challenge received: {challenge}")

    response = hash_response(PASSWORD, challenge)
    print(f"[Client v1] Sending response: {response}")

    # save response for attacker
    with open("saved_response.txt", "w") as f:
        f.write(response)

    client.sendall(response.encode())

    result = client.recv(1024).decode()
    print(f"[Client v1] Server result: {result}")

    client.close()

if __name__ == "__main__":
    main()

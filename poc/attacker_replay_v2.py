import socket

HOST = "127.0.0.1"
PORT = 5001

def main():
    with open("saved_response_v2.txt", "r") as f:
        lines = [x.strip() for x in f.readlines() if x.strip()]
        stolen_response = lines[0]
        stolen_nonce = lines[1]

    attacker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    attacker.connect((HOST, PORT))

    attacker.sendall(b"Md Aminul Islam Raju")

    new_nonce = attacker.recv(1024).decode()
    print(f"[Attacker v2] Server sent new nonce: {new_nonce}")
    print(f"[Attacker v2] Replaying old response bound to old nonce: {stolen_nonce}")

    attacker.sendall(stolen_response.encode())

    result = attacker.recv(1024).decode()
    print(f"[Attacker v2] Server result: {result}")

    attacker.close()

if __name__ == "__main__":
    main()

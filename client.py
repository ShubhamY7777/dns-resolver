import socket

HOST = "127.0.0.1"
PORT = 5053

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    domain = input("\nEnter domain (or 'exit'): ")

    if domain.lower() == "exit":
        break

    client.sendto(domain.encode(), (HOST, PORT))
    response, _ = client.recvfrom(1024)

    print(f"🌐 IP Address: {response.decode()}")
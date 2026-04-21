import socket
from cache import get_from_cache, add_to_cache
from utils import resolve_domain

HOST = "127.0.0.1"
PORT = 5053

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print("🌐 DNS Server Running on port 5053...")

while True:
    data, addr = server.recvfrom(1024)
    domain = data.decode()

    print(f"\n🔍 Query Received: {domain}")

    # Check cache
    cached_ip = get_from_cache(domain)
    if cached_ip:
        print("⚡ Cache Hit")
        server.sendto(cached_ip.encode(), addr)
        continue

    # Resolve domain
    ip, ttl = resolve_domain(domain)

    if ip:
        print(f"✅ Resolved: {ip} (TTL: {ttl})")
        add_to_cache(domain, ip, ttl)
        server.sendto(ip.encode(), addr)
    else:
        print("❌ Failed to resolve")
        server.sendto("ERROR".encode(), addr)
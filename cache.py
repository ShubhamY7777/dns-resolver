import time

cache_store = {}

def get_from_cache(domain):
    if domain in cache_store:
        ip, expiry = cache_store[domain]
        if time.time() < expiry:
            return ip
        else:
            del cache_store[domain]
    return None

def add_to_cache(domain, ip, ttl):
    expiry_time = time.time() + ttl
    cache_store[domain] = (ip, expiry_time)
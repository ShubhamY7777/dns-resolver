import dns.resolver

def resolve_domain(domain):
    try:
        answer = dns.resolver.resolve(domain, 'A')
        ip = answer[0].to_text()
        ttl = answer.rrset.ttl
        return ip, ttl
    except Exception as e:
        return None, None
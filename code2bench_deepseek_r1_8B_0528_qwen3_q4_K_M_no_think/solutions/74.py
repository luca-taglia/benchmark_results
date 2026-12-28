def normalize_base_url(url: str) -> str:
    if url == "":
        return ""
    if "://" in url:
        parts = url.split("://")
        protocol = parts[0]
        host = parts[1]
        if host.startswith('localhost') or host.startswith('192.168') or '.' not in host:
            protocol = 'http'
        else:
            protocol = protocol if protocol in ['http', 'https'] else 'http'
        return f"{protocol}://{host}/"
    else:
        if '://' in url:
            protocol = url.split('://')[0]
        else:
            protocol = 'http'
        if '.' in url:
            host = url
        else:
            host = url
        return f"{protocol}://{host}/"
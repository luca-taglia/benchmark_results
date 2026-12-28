def convert_url(url: str) -> str:
    if url.endswith('/mcp') or url.endswith('/mcp/'):
        return url.rstrip('/mcp') + '/mcp/'
    elif url.endswith('/sse'):
        return url[:-4] + '/mcp/'
    else:
        return url + '/mcp/'
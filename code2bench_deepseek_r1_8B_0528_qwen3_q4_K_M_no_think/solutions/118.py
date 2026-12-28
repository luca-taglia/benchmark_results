def human_count(n: int) -> str:
    if n < 1000:
        return str(n)
    if n < 1000000:
        return f"{n/1000:.2f}K"
    if n < 1000000000:
        return f"{n/1000000:.2f}M"
    if n < 1000000000000:
        return f"{n/1000000000:.2f}B"
    if n < 1000000000000000:
        return f"{n/1000000000000:.2f}T"
    return str(n)
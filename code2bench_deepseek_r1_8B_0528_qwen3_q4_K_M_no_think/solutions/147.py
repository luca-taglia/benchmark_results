def pretty_format_ns(value: int) -> str:
    if value < 1000:
        return f"{value} ns"
    elif value < 1000000:
        us = value / 1000
        return f"{us:.2f} us"
    elif value < 1000000000:
        ms = value / 1000000
        return f"{ms:.2f} ms"
    else:
        seconds = value / 1000000000
        return f"{seconds:.2f} s"
def shquote(arg: str) -> str:
    if any(c in arg for c in ('"', '\\', '#', ' ', '\t', '\n', '\r', '\v', '\f')):
        return repr(arg)
    else:
        return arg
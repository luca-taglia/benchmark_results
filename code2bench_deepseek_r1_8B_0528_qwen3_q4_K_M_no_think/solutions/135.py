def fullwidth_to_halfwidth(s: str) -> str:
    halfwidth = []
    for char in s:
        code = ord(char)
        if 0x3000 == code:
            halfwidth.append(' ')
        elif 0xFF01 <= code <= 0xFF5E:
            halfwidth.append(chr(code - 0xFEE0))
        else:
            halfwidth.append(char)
    return ''.join(halfwidth)
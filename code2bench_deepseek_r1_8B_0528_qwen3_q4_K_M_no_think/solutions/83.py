def is_properly_closed(text: str) -> bool:
    stack = []
    escaped = False
    for char in text:
        if escaped:
            escaped = False
            continue
        if char == '\\':
            escaped = True
        elif char == "'":
            if escaped:
                escaped = False
            else:
                return False
        elif char == '[':
            stack.append('[')
        elif char == ']':
            if not stack:
                return False
            stack.pop()
    return len(stack) == 0
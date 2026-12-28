def extract_block_content(text: str, start_idx: int) -> str:
    stack = []
    n = len(text)
    i = start_idx
    while i < n:
        if text[i] == '{':
            stack.append('{')
            i += 1
        elif text[i] == '}':
            if len(stack) == 0:
                # No matching opening brace, return empty string
                return ''
            stack.pop()
            if len(stack) == 0:
                # Found the matching closing brace, return the extracted block
                return text[start_idx:i+1]
            i += 1
        else:
            i += 1
    return ''
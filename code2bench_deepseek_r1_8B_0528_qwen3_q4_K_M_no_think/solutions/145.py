def remove_consecutive_t(input_str: str) -> str:
    result = []
    count = 0
    for char in input_str:
        if char == 't':
            count += 1
        else:
            count = 0
        if count < 3:
            result.append(char)
    return ''.join(result)
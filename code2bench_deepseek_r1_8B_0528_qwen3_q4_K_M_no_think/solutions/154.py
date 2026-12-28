def split_parameters(params_str: str) -> list:
    stack = []
    i = 0
    n = len(params_str)
    current = ""
    result = []
    brackets = {'<': '>', '{': '}', '[': ']', '(': ')'}
    while i < n:
        if params_str[i] == ',' and not stack:
            result.append(current)
            current = ""
            i += 1
            continue
        elif params_str[i] in brackets.keys():
            stack.append(params_str[i])
            current += params_str[i]
            i += 1
        elif params_str[i] in brackets.values():
            if stack and brackets[stack[-1]] == params_str[i]:
                stack.pop()
                current += params_str[i]
                i += 1
            else:
                # If there's a mismatch, treat the comma as a separator and reset the stack
                if params_str[i] == ',':
                    result.append(current)
                    current = ""
                    i += 1
                    continue
                else:
                    # This should not happen in valid input, but handle it by treating as unmatched and reset
                    result.append(current)
                    current = ""
                    i += 1
                    continue
        else:
            current += params_str[i]
            i += 1
    if current:
        result.append(current)
    return result
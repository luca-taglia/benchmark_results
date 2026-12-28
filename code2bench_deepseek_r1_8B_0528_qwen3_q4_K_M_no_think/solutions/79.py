def find_matching_parenthesis(expression: str, opening_index: int) -> int:
    stack = []
    for i, char in enumerate(expression):
        if char == '(':
            stack.append(i)
        elif char == ')':
            if stack:
                stack.pop()
                if len(stack) == 0:
                    return i
    if stack:
        raise ValueError("No matching closing parenthesis found.")
    else:
        raise ValueError("The character at the given index is not an opening parenthesis.")
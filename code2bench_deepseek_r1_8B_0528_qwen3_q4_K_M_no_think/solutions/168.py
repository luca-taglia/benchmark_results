from typing import List

def get_parenthetical_substrings(text: str) -> List[str]:
    stack = []
    result = []
    start_index = -1
    for i, char in enumerate(text):
        if char == '(':
            stack.append(i)
        elif char == ')':
            if stack:
                start = stack.pop()
                result.append(text[start:i+1])
            else:
                # Unmatched closing parenthesis, skip
                continue
    return result
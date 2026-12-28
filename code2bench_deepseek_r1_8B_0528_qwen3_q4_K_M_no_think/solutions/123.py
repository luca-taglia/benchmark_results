def _find_unclosed(json_str: str) -> list:
    stack = []
    unclosed = []
    i = 0
    while i < len(json_str):
        char = json_str[i]
        if char == '"' and stack and stack[-1] == 'string':
            # Inside a string, skip until the end of the string
            j = i + 1
            while j < len(json_str) and json_str[j] != '"':
                j += 1
                if j < len(json_str) and json_str[j] == '"':
                    # Move to the next character after the closing quote
                    i = j
                    j = i + 1
                    # Check if there's an escaped quote
                    escaped = False
                    while j < len(json_str) and escaped:
                        if json_str[j] == '\\':
                            j += 1
                            if j < len(json_str) and json_str[j] == '"':
                                escaped = False
                            else:
                                j += 1
                        else:
                            break
                    # If we found a closing quote, then we are exiting the string
                    if j < len(json_str) and json_str[j] == '"':
                        stack.pop()  # Remove the string mode from the stack
                        i = j
                        continue
                    else:
                        # We are still inside the string, so we need to handle the rest of the string
                        # But note: we might have an escaped quote, so we need to set the state to string again
                        # Actually, we are already in string mode, so we just continue until the end of the string
                        # We'll set the state to string again and continue
                        stack.append('string')
                        i = j
                        continue
            else:
                # We are exiting the string, so we need to set the state to the previous mode
                if len(stack) > 1:
                    stack.pop()  # Remove the string mode
                i += 1
        elif char == '"' and not stack:
            # Not inside a string, just a quote character
            i += 1
        else:
            # Check for opening braces and brackets
            if char == '{' or char == '[':
                stack.append(char)
                unclosed.append(char)
                i += 1
            elif char == '}' and stack and stack[-1] == '{':
                stack.pop()
                i += 2  # Skip the closing brace and the next character if it's part of a string?
                # Actually, we are at the closing brace, so we just move to the next character
                i += 1
            elif char == ']' and stack and stack[-1] == '[':
                stack.pop()
                i += 1
            else:
                # This closing brace or bracket doesn't match the top of the stack, so it's invalid and we ignore it
                i += 1

    return unclosed
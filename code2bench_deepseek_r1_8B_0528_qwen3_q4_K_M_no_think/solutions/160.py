def _extract_balanced_json(text: str) -> str:
    """Extract a complete JSON object by counting balanced braces.

    This function scans the input text to find the first occurrence of an opening brace '{' and then
    iterates through the text to find the corresponding closing brace '}' that balances the braces.
    It handles nested JSON objects, escaped characters, and strings within the JSON. If the braces
    are not balanced, the function returns the original text.

    Args:
        text (str): The input text containing a potential JSON object.

    Returns:
        str: The extracted JSON object if the braces are balanced, otherwise the original text.
    """
    if not text:
        return text

    brace_count = 0
    in_string = False
    escape_next = False

    for char in text:
        if escape_next:
            escape_next = False
            continue

        if char == '"' and not in_string:
            in_string = True
        elif char == '"' and in_string:
            in_string = False

        elif char == '\\' and in_string:
            escape_next = True

        elif char == '{' and not in_string:
            brace_count += 1
        elif char == '}' and not in_string:
            brace_count -= 1

            if brace_count == 0:
                return text[:text.index(char)+1]

    return text
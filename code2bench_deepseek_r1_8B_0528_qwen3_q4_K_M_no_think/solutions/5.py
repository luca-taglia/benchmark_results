def last_boxed_only_string(string: str) -> str | None:
    if not string:
        return None
    # Find the last occurrence of either "\\boxed" or "\\fbox"
    last_boxed_index = string.rfind('\\boxed')
    last_fbox_index = string.rfind('\\fbox')
    # If neither is found, return None
    if last_boxed_index == -1 and last_fbox_index == -1:
        return None
    # Determine the starting index for the last occurrence
    if last_boxed_index == -1:
        start_index = last_fbox_index
    elif last_fbox_index == -1:
        start_index = last_boxed_index
    else:
        # If both are found, choose the one that appears later
        start_index = max(last_boxed_index, last_fbox_index)
    # Now, from the start_index, we look for the next '$' or the end of the string
    end_index = string.find('$', start_index)
    if end_index == -1:
        # No '$' found after the start, return the substring from start_index to the end
        return string[start_index:]
    else:
        # Return the substring from start_index to the end_index (the '$' character)
        return string[start_index:end_index]
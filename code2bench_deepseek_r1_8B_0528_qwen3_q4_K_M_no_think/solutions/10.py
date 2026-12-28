def extract_boxed_answer(text: str) -> str | None:
    # Split the text by 'boxed{' to get parts
    parts = text.split('boxed{')
    # If there's no 'boxed{' in the text, return None
    if len(parts) <= 1:
        return None
    
    # We are interested in the last part after the last 'boxed{'
    last_part = parts[-1]
    
    # Now, we need to find the matching closing brace for the last 'boxed{'
    # We'll traverse the last_part and keep track of brace balance
    balance = 0
    for char in last_part:
        if char == '{':
            balance += 1
        elif char == '}':
            balance -= 1
            if balance == 0:
                # We found the end of the boxed content
                return last_part[:char]  # Actually, we want to return the substring until this closing brace, but note: the split already removed the 'boxed{', so we return the part until the closing brace (excluding the 'boxed{' prefix)
    
    # If we didn't find a matching closing brace, return None
    return None
def validate_word_constraint(text: str, N: int, quantifier: str) -> bool:
    # Strip leading and trailing whitespace
    cleaned_text = text.strip()
    # Split the text into words and count them
    words = cleaned_text.split()
    word_count = len(words)
    # Check the constraint based on the quantifier
    if quantifier == "at least":
        return word_count >= N
    elif quantifier == "at most":
        return word_count <= N
    elif quantifier == "around":
        # Calculate tolerance: 10% of N, but at least 1 word
        tolerance = max(int(N * 0.1), 1)
        # Check if word_count is within [N - tolerance, N + tolerance]
        return N - tolerance <= word_count <= N + tolerance
    else:
        # If quantifier is not one of the expected values, return False
        return False
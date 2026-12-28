def similarity_score(s1: str, s2: str) -> float:
    # Calculate the common prefix length
    prefix_len = 0
    for i in range(min(len(s1), len(s2))):
        if s1[i] == s2[i]:
            prefix_len += 1
        else:
            break
    
    # Calculate the common suffix length
    suffix_len = 0
    # Traverse from the end to the beginning
    for i in range(1, min(len(s1), len(s2)) + 1):
        if s1[-i] == s2[-i]:
            suffix_len += 1
        else:
            break
    
    # Compute the score
    score = len(s1) + len(s2) - 2.0 * (prefix_len + suffix_len)
    
    return score
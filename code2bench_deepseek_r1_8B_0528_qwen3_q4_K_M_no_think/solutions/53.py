def levenshtein(s1: str, s2: str) -> int:
    if s1 == s2:
        return 0
    len_s1 = len(s1)
    len_s2 = len(s2)
    # Create a matrix to store the edit distances
    dp = [[0] * (len_s2 + 1) for _ in range(len_s1 + 1)]
    # Initialize the matrix with base cases
    for i in range(len_s1 + 1):
        dp[i][0] = i
    for j in range(len_s2 + 1):
        dp[0][j] = j
    # Fill the dp matrix
    for i in range(1, len_s1 + 1):
        for j in range(1, len_s2 + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                # Substitution
                substitution = dp[i-1][j-1] + 1
                # Deletion in s1
                deletion = dp[i-1][j] + 1
                # Insertion in s1 (deletion in s2)
                insertion = dp[i][j-1] + 1
                dp[i][j] = min(substitution, deletion, insertion)
    return dp[len_s1][len_s2]
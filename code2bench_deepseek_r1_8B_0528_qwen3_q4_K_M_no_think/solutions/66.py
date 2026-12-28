def calculate_edit_distance(code1: str, code2: str) -> int:
    if code1 == code2:
        return 0
    
    m = len(code1)
    n = len(code2)
    
    # Create a 2D array to store the edit distances
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Initialize the dp array
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
        
    # Fill the dp array
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if code1[i - 1] == code2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # If characters are different, consider the minimum of the three operations
                dp[i][j] = min(
                    dp[i - 1][j] + 1,   # Deletion
                    dp[i][j - 1] + 1,   # Insertion
                    dp[i - 1][j - 1] + 1  # Substitution
                )
                
    return dp[m][n]
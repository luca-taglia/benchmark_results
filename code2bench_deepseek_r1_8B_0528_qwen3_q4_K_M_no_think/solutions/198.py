def _calculate_phrase_similarity(text1: str, text2: str) -> float:
    if not text1 or not text2:
        return 0.0
    
    # Convert both texts to lowercase for case-insensitive comparison
    text1_lower = text1.lower()
    text2_lower = text2.lower()
    
    # Split the texts into words
    words1 = text1_lower.split()
    words2 = text2_lower.split()
    
    # Generate two-word phrases from text1
    two_word_phrases = []
    for i in range(len(words1) - 1):
        phrase = words1[i] + " " + words1[i+1]
        two_word_phrases.append(phrase)
    
    # Generate three-word phrases from text1
    three_word_phrases = []
    for i in range(len(words1) - 2):
        phrase = words1[i] + " " + words1[i+1] + " " + words1[i+2]
        three_word_phrases.append(phrase)
    
    # Count matching two-word phrases and three-word phrases
    score = 0.0
    for phrase in two_word_phrases:
        if phrase in words2:
            score += 0.1
    
    for phrase in three_word_phrases:
        if phrase in words2:
            score += 0.15
    
    # Cap the score at 0.3
    if score > 0.3:
        score = 0.3
    
    return score
from typing import List

def merge_short_sentences_en(sens: List[str]) -> List[str]:
    if not sens:
        return []
    if len(sens) == 1:
        return sens
    
    result = []
    i = 0
    while i < len(sens):
        # Split the current sentence into words
        words = sens[i].split()
        # If the sentence has 2 or fewer words, merge with the next one
        if len(words) <= 2:
            # Check if there is a next sentence
            if i + 1 < len(sens):
                # Merge the current short sentence with the next one
                merged_sentence = sens[i] + " " + sens[i+1]
                # Remove the next sentence and process the merged one
                sens.pop(i+1)
                sens[i] = merged_sentence
            else:
                # If no next sentence, just keep the current one
                result.append(sens[i])
                i += 1
                continue
        # If the sentence is long enough, add it to the result and move to the next
        result.append(sens[i])
        i += 1
    
    return result
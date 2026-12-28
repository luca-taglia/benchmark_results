from typing import List

def merge_short_sentences_latin(sens: List[str]) -> List[str]:
    if len(sens) == 0:
        return []
    output = []
    i = 0
    while i < len(sens):
        current = sens[i]
        if len(current.split()) <= 2:
            # If the current sentence is short, merge with the next one if available
            if i + 1 < len(sens):
                next_sentence = sens[i+1]
                # Check if the next sentence is also short, then merge recursively
                if len(next_sentence.split()) <= 2:
                    # We'll merge the current and next, and then look for the next next
                    merged = current + " " + next_sentence
                    # Recursively merge until we find a long sentence or end of list
                    while i + 1 < len(sens) and len(sens[i+1].split()) <= 2:
                        merged += " " + sens[i+1]
                        i += 1
                    output.append(merged)
                else:
                    # If the next sentence is long, then merge current with it and move to the next index
                    merged = current + " " + next_sentence
                    output.append(merged)
                    i += 2  # Skip the next sentence since it's merged
            else:
                # If there's no next sentence, then just append the current (short) sentence
                output.append(current)
                i += 1
        else:
            # If the current sentence is long, just append it and move to the next
            output.append(current)
            i += 1
    return output
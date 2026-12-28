from typing import List, Dict

def group_sentences(corrected_srt: List[Dict[str, float]], threshold: float = 1.0) -> List[List[Dict[str, float]]]:
    if not corrected_srt:
        return []
    
    groups = []
    current_group = [corrected_srt[0]]
    
    for i in range(1, len(corrected_srt)):
        current_sentence = corrected_srt[i]
        previous_sentence = corrected_srt[i-1]
        
        if current_sentence['start'] - previous_sentence['end'] <= threshold:
            current_group.append(current_sentence)
        else:
            groups.append(current_group)
            current_group = [current_sentence]
    
    if current_group:
        groups.append(current_group)
    
    return groups
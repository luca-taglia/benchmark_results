from typing import List, Dict

def _get_confidence_distribution(confidences: List[float]) -> Dict[str, int]:
    high_count = 0
    medium_count = 0
    low_count = 0
    for score in confidences:
        if score >= 0.8:
            high_count += 1
        elif 0.6 <= score < 0.8:
            medium_count += 1
        else:
            low_count += 1
    return {'high': high_count, 'medium': medium_count, 'low': low_count}
from typing import List

def _apply_stops(text: str, stop: List[str]) -> str:
    if not stop or len(stop) == 0:
        return text.strip()
    for word in stop:
        index = text.find(word)
        if index != -1:
            return text[:index].strip()
    return text.strip()
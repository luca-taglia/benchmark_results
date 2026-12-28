from typing import List

def wrap_text_for_svg(text: str, max_width: int = 80) -> List[str]:
    if max_width <= 0:
        raise ValueError("max_width must be positive")
    if len(text) == 0:
        return [""]
    words = text.split()
    lines = []
    current_line = words[0]
    for word in words[1:]:
        if len(current_line) + 1 <= max_width:
            current_line += " " + word
        else:
            lines.append(current_line)
            current_line = word
    lines.append(current_line)
    return lines
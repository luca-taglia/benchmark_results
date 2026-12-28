from typing import List

def _collapse_repeated_lines(lines: List[str]) -> List[str]:
    if not lines:
        return []
    collapsed = []
    current_line = lines[0]
    count = 1
    for i in range(1, len(lines)):
        if lines[i] == current_line:
            count += 1
        else:
            collapsed.append(f"{current_line} (Repeated {count} times)")
            current_line = lines[i]
            count = 1
    collapsed.append(f"{current_line} (Repeated {count} times)")
    return collapsed
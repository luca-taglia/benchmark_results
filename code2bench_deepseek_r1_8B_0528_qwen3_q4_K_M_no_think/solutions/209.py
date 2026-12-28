def _clean_content(content: str) -> str:
    lines = content.split('\n')
    cleaned_lines = []
    for line in lines:
        cleaned_line = line.rstrip()
        if cleaned_line:  # if the line is not empty
            cleaned_lines.append(cleaned_line)
    return '\n'.join(cleaned_lines)
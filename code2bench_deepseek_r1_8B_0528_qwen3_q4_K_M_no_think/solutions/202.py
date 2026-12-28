from typing import List

def _parse_keywords_fallback(response: str) -> List[str]:
    lines = response.split('\n')
    keywords = []
    for line in lines:
        stripped_line = line.strip()
        if not stripped_line:
            continue
        # Remove leading dashes, asterisks, or bullet points
        if stripped_line.startswith('-') or stripped_line.startswith('*') or stripped_line.startswith('•'):
            stripped_line = stripped_line[1:].strip()
        # Check for numbered list and skip if it starts with a number followed by a period
        elif stripped_line.startswith('1.') or stripped_line.startswith('2.') or stripped_line.startswith('3.') or stripped_line.startswith('4.') or stripped_line.startswith('5.') or stripped_line.startswith('6.') or stripped_line.startswith('7.') or stripped_line.startswith('8.') or stripped_line.startswith('9.') or stripped_line.startswith('0.'):
            continue
        # Remove surrounding quotes
        if (stripped_line.startswith("'") and stripped_line.endswith("'")) or (stripped_line.startswith('"') and stripped_line.endswith('"')):
            stripped_line = stripped_line[1:-1]
        # Add the keyword if it's non-empty
        if stripped_line:
            keywords.append(stripped_line)
    # Truncate to the first 10 keywords
    if len(keywords) > 10:
        keywords = keywords[:10]
    return keywords
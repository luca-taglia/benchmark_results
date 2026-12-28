def split_continuous_references(text: str) -> str:
    if text.count('[') != 1 or text.count(']') != 1:
        return text
    if ',' not in text:
        return text
    parts = text.split(',')
    if len(parts) == 1:
        return text
    start_tag = parts[0].strip()
    end_tag = parts[1].strip()
    if start_tag.startswith('[') and end_tag.endswith(']'):
        return start_tag + end_tag
    else:
        return text
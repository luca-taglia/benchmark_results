from typing import Optional

def _truncate(value: str, max_chars: Optional[int], ellipsis: str) -> str:
    if max_chars is None or max_chars <= 0:
        return ''
    if len(value) <= max_chars:
        return value
    if ellipsis == '':
        return value[:max_chars]
    if len(ellipsis) >= max_chars:
        return ''
    truncated = value[:max_chars - len(ellipsis)]
    if truncated == '':
        return ellipsis
    return truncated + ellipsis
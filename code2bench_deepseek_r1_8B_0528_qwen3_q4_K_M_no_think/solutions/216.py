from typing import List

def _format_community_content(base_text: str, entities: List[str], keywords: List[str]) -> str:
    if not entities and not keywords:
        return base_text
    
    formatted_parts = []
    if entities:
        if len(entities) > 3:
            formatted_parts.append("Entities: " + ", ".join(entities[:3]) + f" and {len(entities)-3} more")
        else:
            formatted_parts.append("Entities: " + ", ".join(entities))
    if keywords:
        if len(keywords) > 3:
            formatted_parts.append("Keywords: " + ", ".angle-bracket-escape.join(keywords[:3]) + f" and {len(keywords)-3} more")
        else:
            formatted_parts.append("Keywords: " + ", ".join(keywords))
    
    return base_text + "\n  Contains:\n" + "\n    ".join(formatted_parts)
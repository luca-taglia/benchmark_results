from typing import Dict, Any

def _extract_message_text(msg: Dict[str, Any]) -> str:
    content = msg.get('content')
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, dict) and item.get('type') == 'text':
                parts.append(item.get('text', ''))
            elif isinstance(item, dict) and item.get('type') == 'image_url':
                parts.append('[IMAGE]')
            else:
                parts.append(str(item))
        return ' '.join(parts)
    else:
        return str(content)
from typing import Dict, Any

def display_desc_to_display_path(display_desc: Dict[str, Any]) -> str:
    path = display_desc.get('path', '')
    display = display_desc.get('display', '').lstrip(':') if 'display' in display_desc else ''
    options_str = display_desc.get('options_str', '')
    
    if path:
        uri = path
        if display:
            uri += '#' + display
        if options_str:
            uri += '?' + options_str
    else:
        uri = ''
        if display:
            uri = '#' + display
        if options_str:
            uri += '?' + options_str
    
    return uri
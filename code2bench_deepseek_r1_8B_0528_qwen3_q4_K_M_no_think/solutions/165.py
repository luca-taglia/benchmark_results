from typing import Dict, Optional

def build_csp_header(csp_config: Dict[str, str]) -> Optional[str]:
    if not csp_config:
        return None
    parts = []
    for directive, value in csp_config.items():
        if value:
            parts.append(f"{directive} {value}")
        else:
            parts.append(directive)
    return "; ".join(parts)
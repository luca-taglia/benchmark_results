from typing import Dict, Any

def deep_merge(defaults: Dict[str, Any], current: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(defaults, dict) or not isinstance(current, dict):
        return defaults
    
    merged = {}
    for key, value in defaults.items():
        if key in current:
            if isinstance(value, dict) and isinstance(current[key], dict):
                merged[key] = deep_merge(value, current[key])
            else:
                # If types differ, use the value from defaults
                merged[key] = value
        else:
            merged[key] = value
    
    # Add any keys from current that are not in defaults
    for key in current:
        if key not in merged:
            merged[key] = current[key]
    
    return merged
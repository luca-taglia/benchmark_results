from typing import Dict, List, Union, Any

def rename_keys(data: Union[Dict, List, Any], key_mapping: Dict[str, str]) -> Union[Dict, List, Any]:
    if isinstance(data, dict):
        return {key_mapping.get(k, k): rename_keys(v, key_mapping) for k, v in data.items()}
    elif isinstance(data, list):
        return [rename_keys(item, key_mapping) for item in data]
    else:
        return data
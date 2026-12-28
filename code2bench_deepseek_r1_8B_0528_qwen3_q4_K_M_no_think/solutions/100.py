from typing import List, Union, Dict

def extract_weave_refs_from_value(value: Union[str, Dict, List]) -> List[str]:
    weave_refs = []
    if isinstance(value, str) and value.startswith('weave:///'):
        weave_refs.append(value)
    elif isinstance(value, dict):
        for key, val in value.items():
            weave_refs.extend(extract_weave_refs_from_value(val))
    elif isinstance(value, list):
        for item in value:
            weave_refs.extend(extract_weave_refs_from_value(item))
    return weave_refs
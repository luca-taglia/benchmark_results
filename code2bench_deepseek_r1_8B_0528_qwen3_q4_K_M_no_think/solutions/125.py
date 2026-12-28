from typing import Any, Union

def flatten(obj: Union[dict, list, Any], parent_key: str = "", sep: str = ".") -> dict:
    flat_dict = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            new_key = parent_key + sep + key if parent_key else key
            flat_dict.update(flatten(value, new_key, sep))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            new_key = parent_key + sep + str(index) if parent_key else str(index)
            flat_dict[new_key] = value
    else:
        flat_dict[parent_key] = obj
    return flat_dict
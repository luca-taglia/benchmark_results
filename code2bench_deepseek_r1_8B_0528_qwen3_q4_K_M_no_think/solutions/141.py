from typing import Union, Dict, List

def count_todos(obj: Union[dict, list, str]) -> int:
    count = 0
    if isinstance(obj, str):
        stripped = obj.strip()
        if stripped == 'TODO: translate':
            count += 1
    elif isinstance(obj, list) or isinstance(obj, dict):
        for item in obj if isinstance(obj, list) else obj.values():
            count += count_todos(item)
    return count
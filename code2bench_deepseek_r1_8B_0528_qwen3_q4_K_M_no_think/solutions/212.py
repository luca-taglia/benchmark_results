from typing import Any, List

def prepare_value(value: Any) -> List[Any]:
    if value is None or value == "":
        return []
    elif isinstance(value, list):
        return value
    elif isinstance(value, str):
        return [item.strip().lower() for item in value.split(",")]
    else:
        return value
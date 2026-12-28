from typing import Any, List, Dict

def _convert_dicts_to_rows(data: List[Dict[str, Any]], headers: List[str]) -> List[List[str]]:
    if not headers:
        raise ValueError("headers must not be empty")
    result = []
    for row in data:
        new_row = []
        for header in headers:
            value = row.get(header, None)
            if value is None:
                new_row.append('')
            else:
                new_row.append(str(value))
        result.append(new_row)
    return result
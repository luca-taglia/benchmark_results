from typing import List, Dict, Any

def list_of_dict_to_dict_of_list(list_of_dict: List[Dict[Any, Any]]) -> Dict[Any, List[Any]]:
    if not list_of_dict:
        return {}
    first_dict = list_of_dict[0]
    for d in list_of_dict:
        assert set(d.keys()) == set(first_dict.keys()), "All dictionaries must have the same keys"
    result = {}
    for key in first_dict:
        result[key] = [d[key] for d in list_of_dict]
    return result
from typing import List, Tuple, Dict, Any

def conditioning_set_values(conditioning: List[Tuple[str, Dict[str, Any]]], values: Dict[str, Any] = {}, append: bool = False) -> List[Tuple[str, Dict[str, Any]]]:
    new_conditioning = []
    for key, d in conditioning:
        new_d = d.copy()
        for k, v in values.items():
            if k in new_d and append:
                # If the key already exists and we are appending, concatenate the values
                # Assuming the existing value is a string and the new value is also a string
                # If the existing value is not a string, we might need to handle differently, but the problem doesn't specify
                # Let's assume that if we are appending, the existing value is a string and we are appending a string
                # If not, we might just replace or handle differently, but the problem says to append only if existing is there and append flag is True
                # We'll do: if the key exists and append is True, then we'll try to concatenate the existing string with the new string
                # Otherwise, we replace
                if isinstance(new_d[k], str) and isinstance(v, str):
                    new_d[k] = new_d[k] + v
                else:
                    # If not string, then replace
                    new_d[k] = v
            else:
                new_d[k] = v
        new_conditioning.append((key, new_d))
    return new_conditioning
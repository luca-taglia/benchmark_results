from typing import List

def compress_token_type_ids(token_type_ids: List[int]) -> int:
    if not all(x == 0 or x == 1 for x in token_type_ids):
        raise ValueError("Token type IDs must consist of only 0s and 1s.")
    if any(token_type_ids[i] == 1 and token_type_ids[i+1] == 0 for i in range(len(token_type_ids)-1)):
        raise ValueError("The sequence must be zeros followed by ones.")
    try:
        index = token_type_ids.index(1)
        return index
    except ValueError:
        return len(token_type_ids)
from typing import List, Union

def get_predicates(conds: Union[str, List]) -> List[str]:
    if not isinstance(conds, list):
        raise AssertionError("Input must be a list")
    result = []
    stack = [conds]
    while stack:
        current = stack.pop()
        if isinstance(current, list):
            if len(current) == 0:
                continue
            first_element = current[0]
            if isinstance(first_element, list):
                stack.append(first_element)
            else:
                result.append(str(first_element))
        else:
            # This case should not happen because we check input is list
            # But included for safety
            continue
    return result
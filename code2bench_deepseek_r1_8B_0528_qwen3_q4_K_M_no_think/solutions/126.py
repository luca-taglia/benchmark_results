from typing import List, Union

def combine_nums(a: Union[int, str], b: Union[int, str]) -> List[List[Union[int, str]]]:
    # Convert inputs to integers
    try:
        a_int = int(a)
        b_int = int(b)
    except ValueError as e:
        raise ValueError("Both inputs must be convertible to integers") from e

    results = []
    
    # Always include addition and multiplication
    results.append([a_int + b_int, f"{a} + {b} = {a_int + b_int}"])
    results.append([a_int * b_int, f"{a} * {b} = {a_int * b_int}"])
    
    # Include subtraction based on which is larger
    if a_int > b_int:
        results.append([a_int - b_int, f"{a} - {b} = {a_int - b_int}"])
    else:
        results.append([b_int - a_int, f"{b} - {a} = {b_int - a_int}"])
    
    # Include division only if divisor is non-zero and dividend is divisible by divisor
    if b_int != 0 and a_int % b_int == 0:
        results.append([a_int // b_int, f"{a} / {b} = {a_int // b_int}"])
    elif a_int != 0 and b_int % a_int == 0:
        results.append([b_int // a_int, f"{b} / {a} = {b_int // a_int}"])
    
    return results
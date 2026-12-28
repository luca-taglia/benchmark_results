from typing import List, Tuple

def increment_version(old_version: List[str], increment: Tuple[int, ...]) -> List[str]:
    # If increment is empty, return the old_version
    if not increment:
        return old_version
    
    # Convert the old_version parts to integers for easier manipulation
    version_ints = [int(part) for part in old_version]
    
    # Increment the specified parts and reset subsequent parts to 0
    for idx, inc_val in enumerate(increment):
        if inc_val == 1:
            version_ints[idx] += 1
        elif inc_val > 1:
            # For increments greater than 1, we need to handle the carry-over
            # First, reset all parts from this index onwards to 0
            version_ints = version_ints[:idx+1] + [0] * (len(old_version) - idx - 1)
            # Then, increment the part at the given index by the specified value
            version_ints[idx] += inc_val
    
    # Convert the integers back to strings
    return [str(part) for part in version_ints]
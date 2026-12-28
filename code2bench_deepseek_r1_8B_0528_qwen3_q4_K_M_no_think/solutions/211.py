from typing import List

def _get_device_combinations(device_indices: List[int]) -> List[List[int]]:
    sorted_indices = sorted(device_indices)
    result = []
    n = len(sorted_indices)
    for r in range(1, n+1):
        for combination in __import__('itertools').combinations(sorted_indices, r):
            result.append(list(combination))
    return sorted(result, key=lambda x: (len(x), x))
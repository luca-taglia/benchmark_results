from typing import List

def find_closest_aspect_ratio(aspect_ratio: float, target_ratios: List[List[int]], width: int, height: int, image_size: int) -> List[int]:
    closest_ratio = None
    min_diff = float('inf')
    for ratio in target_ratios:
        target = ratio[0] / ratio[1]
        diff = abs(aspect_ratio - target)
        if diff < min_diff:
            min_diff = diff
            closest_ratio = ratio
        elif diff == min_diff:
            # Calculate the area for the current closest and the new candidate
            current_area = closest_ratio[0] * closest_ratio[1]
            candidate_area = ratio[0] * ratio[1]
            if candidate_area > current_area:
                closest_ratio = ratio
    return closest_ratio
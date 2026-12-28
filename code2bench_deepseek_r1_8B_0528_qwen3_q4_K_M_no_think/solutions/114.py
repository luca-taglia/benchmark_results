from typing import List

def CalculateAlpha(
    distances: List[float],
    fade_end: float = 10,
    fade_start: float = 30,
    max_fade_start: float = 150,
    max_fade_end: float = 170,
    verbose: bool = False,
) -> float:
    if not distances:
        return 0.0
    
    avg_distance = sum(distances) / len(distances)
    
    if avg_distance < fade_end:
        return 0.0
    elif fade_end <= avg_distance < fade_start:
        # Linear interpolation from fade_end to fade_start
        # Alpha goes from 0 to 255 as distance increases from fade_end to fade_start
        # The range of distance is (fade_start - fade_end)
        # The range of alpha is 255
        # So, alpha = 255 * (avg_distance - fade_end) / (fade_start - fade_end)
        return 255.0 * (avg_distance - fade_end) / (fade_start - fade_end)
    elif fade_start <= avg_distance < max_fade_start:
        return 255.0
    elif max_fade_start <= avg_distance < max_fade_end:
        # Linear interpolation from max_fade_start to max_fade_end
        # Alpha goes from 255 to 0 as distance increases from max_fade_start to max_fade_end
        # The range of distance is (max_fade_end - max_fade_start)
        # The range of alpha is -255
        # So, alpha = 255.0 - 255.0 * (avg_distance - max_fade_start) / (max_fade_end - max_fade_start)
        return 255.0 - 255.0 * (avg_distance - max_fade_start) / (max_fade_end - max_fade_start)
    else:  # avg_distance >= max_fade_end
        return 0.0
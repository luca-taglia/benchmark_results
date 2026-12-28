from typing import List

def build_buckets(mantissa_lst: List[int], max_value: int) -> List[int]:
    buckets = []
    power = 0
    while True:
        for mantissa in mantissa_lst:
            value = mantissa * (10 ** power)
            if value > max_value:
                break
            buckets.append(value)
        else:
            power += 1
            continue
        break
    return buckets
from typing import List

def get_minimum_num_micro_batch_size(total_lengths: List[int], max_tokens_per_gpu: int) -> int:
    if not total_lengths:
        return 0
    batches = []
    for length in total_lengths:
        batch_found = False
        for batch in batches:
            if sum(batch) + length <= max_tokens_per_gpu:
                batch.append(length)
                batch_found = True
                break
        if not batch_found:
            batches.append([length])
    return len(batches)
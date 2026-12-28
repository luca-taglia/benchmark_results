from typing import List

def greedy_partition(seqlen_list: List[int], k_partitions: int, equal_size: bool) -> List[List[int]]:
    if equal_size:
        assert len(seqlen_list) % k_partitions == 0, "Number of sequence lengths must be divisible by k_partitions"
        n = len(seqlen_list)
        k = k_partitions
        partition_size = n // k
        partitions = [[] for _ in range(k)]
        for idx, length in enumerate(seqlen_list):
            part_index = idx % k
            partitions[part_index].append(length)
        return partitions
    else:
        partitions = [[] for _ in range(k_partitions)]
        current_sums = [0] * k_partitions
        # Sort the sequence lengths in descending order to assign the largest ones first
        seqlen_list.sort(reverse=True)
        for i, length in enumerate(seqlen_list):
            # Find the partition with the smallest current sum
            min_sum_index = current_sums.index(min(current_sums))
            partitions[min_sum_index].append(length)
            current_sums[min_sum_index] += length
        return partitions
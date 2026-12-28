from typing import List

def sample_indices(N: int, stride: int, expand_ratio: float, c: int) -> List[int]:
    indices = []
    current_bucket_width = stride
    start = 0
    
    while start < N:
        # Calculate the end of the current bucket
        end = start + current_bucket_width
        
        # If the bucket goes beyond N, adjust it to the last index
        if end >= N:
            end = N - 1
        
        # Sample indices within the current bucket
        for i in range(start, end + 1):
            # For each index, include neighboring indices if they exist
            for j in range(-c, c + 1):
                neighbor = i + j
                if 0 <= neighbor < N:
                    indices.append(neighbor)
        
        # Move to the next bucket and update the bucket width
        start = end + 1
        current_bucket_width = int(current_bucket_width * expand_ratio)
        
        # If the bucket width becomes too large, set it to a maximum value to avoid skipping too many indices
        if current_bucket_width > N:
            current_bucket_width = N
    
    return indices
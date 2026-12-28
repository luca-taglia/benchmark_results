from typing import List, Optional

def match_size(image_size: List[List[int]], h: int, w: int) -> Optional[List[int]]:
    # If no image sizes are provided, return None
    if not image_size:
        return None
    
    # Calculate the maximum dimension of the target
    max_target = max(h, w)
    
    # Initialize variables to keep track of the best match
    best_size = None
    best_size_diff = float('inf')
    best_aspect_diff = float('inf')
    
    # Iterate over each available image size
    for size in image_size:
        # Unpack the width and height of the current image size
        img_w, img_h = size
        
        # Calculate the absolute difference between the maximum dimension of the image size and the target
        size_diff = abs(max(img_w, img_h) - max_target)
        
        # Calculate the aspect ratio of the image size and the target
        aspect_img = img_w / img_h
        aspect_target = w / h
        
        # Calculate the absolute difference between the aspect ratios
        aspect_diff = abs(aspect_img - aspect_target)
        
        # If this is the first candidate, set it as the best
        if best_size is None:
            best_size = size
            best_size_diff = size_diff
            best_aspect_diff = aspect_diff
        else:
            # Compare the current candidate with the best so far
            if size_diff < best_size_diff:
                best_size = size
                best_size_diff = size_diff
                best_aspect_diff = aspect_diff
            elif size_diff == best_size_diff:
                # If the size differences are the same, compare the aspect ratios
                if aspect_diff < best_aspect_diff:
                    best_size = size
                    best_aspect_diff = aspect_diff
    
    return best_size
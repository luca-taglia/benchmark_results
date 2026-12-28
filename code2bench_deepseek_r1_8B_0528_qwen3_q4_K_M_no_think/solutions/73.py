from typing import List, Dict

def filter_contained_bboxes(bboxes: List[Dict[str, int]]) -> List[Dict[str, int]]:
    if not bboxes:
        return []
    
    # We'll use a set to store indices of boxes to be removed
    to_remove = set()
    
    # Iterate through all pairs of bounding boxes
    for i, bbox1 in enumerate(bboxes):
        for j, bbox2 in enumerate(bboxes):
            if i != j:
                # Check if bbox1 is contained in bbox2
                if bbox1['column_min'] >= bbox2['column_min'] and \
                   bbox1['row_min'] >= bbox2['row_min'] and \
                   bbox1['column_max'] <= bbox2['column_max'] and \
                   bbox1['row_max'] <= bbox2['row_max']:
                    to_remove.add(i)
                    break  # No need to check further if bbox1 is contained in bbox2
    
    # Create a new list excluding the indices in to_remove
    filtered_bboxes = [bbox for idx, bbox in enumerate(bboxes) if idx not in to_remove]
    
    return filtered_bboxes
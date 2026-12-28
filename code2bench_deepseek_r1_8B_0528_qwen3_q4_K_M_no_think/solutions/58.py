from typing import List

def insert_lines_into_block(block_bbox: List[float], line_height: float, page_w: float, page_h: float) -> List[List[float]]:
    x0, y0, x1, y1 = block_bbox
    block_height = y1 - y0
    block_width = x1 - x0
    
    # Rule 1: If the block height is less than twice the line height, return one line.
    if block_height < 2 * line_height:
        return [[x0, y0, x1, y0 + line_height]]
    
    # Rule 2: If the block height is greater than 25% of the page height and the block width is between 25% and 50% of the page width, calculate lines based on block height and line height.
    if block_height > 0.25 * page_h and 0.25 * page_w <= block_width <= 0.5 * page_w:
        num_lines = int(block_height / line_height)
        lines = []
        for i in range(num_lines):
            y_start = y0 + i * line_height
            lines.append([x0, y_start, x1, y_start + line_height])
        return lines
    
    # Rule 3: If the block width is greater than 40% of the page width, divide into 3 lines.
    if block_width > 0.4 * page_w:
        num_lines = 3
        lines = []
        for i in range(num_lines):
            y_start = y0 + i * (block_height / num_lines)
            lines.append([x0, y_start, x1, y_start + line_height])
        return lines
    
    # Rule 4: If the block width is between 25% and 40% of the page width, calculate lines based on block height and line height.
    if 0.25 * page_w <= block_width <= 0.4 * page_w:
        num_lines = int(block_height / line_height)
        lines = []
        for i in range(num_lines):
            y_start = y0 + i * (block_height / num_lines)
            lines.append([x0, y_start, x1, y_start + line_height])
        return lines
    
    # Rule 5: If the block width is less than 25% of the page width and the block height to width ratio is greater than 1.2, return one line. Otherwise, return two lines.
    if block_width < 0.25 * page_w:
        aspect_ratio = block_height / block_width
        if aspect_ratio > 1.2:
            return [[x0, y0, x1, y0 + line_height]]
        else:
            num_lines = 2
            lines = []
            for i in range(num_lines):
                y_start = y0 + i * (block_height / num_lines)
                lines.append([x0, y_start, x1,  y_start + line_height])
            return lines
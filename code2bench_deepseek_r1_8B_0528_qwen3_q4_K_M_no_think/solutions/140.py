from typing import List

def get_replaced_content(
    content: List[str],
    extras_list: List[str],
    start_line: str,
    end_line: str,
    prefix: str,
    suffix: str,
    add_empty_lines: bool,
) -> List[str]:
    # Create a copy of the original content to avoid modifying it directly
    new_content = content.copy()
    # We'll traverse the content and look for the start_line and end_line
    # We need to find the indices of the start_line and end_line
    # But note: there might be multiple occurrences, so we should consider the first occurrence of start_line and the corresponding end_line after it
    # However, the problem does not specify which occurrence to use. We assume the first occurrence.
    # We'll search for the start_line and then the end_line after it
    start_index = -1
    end_index = -1
    for i in range(len(new_content)):
        if new_content[i] == start_line:
            start_index = i
            # Look for the end_line starting from the next line
            for j in range(i+1, len(new_content)):
                if new_content[j] == end_line:
                    end_index = j
                    break
            if end_index != -1:
                break

    # If we didn't find the start_line or the end_line, return the original content
    if start_index == -1 or end_index == -1:
        return new_content

    # Now, we want to insert the extras_list between start_index and end_index
    # But note: the extras_list might be empty, and we have the option to add empty lines
    # We'll remove the lines from start_index to end_index (inclusive) and then insert the extras_list and optionally empty lines
    # Then we'll put back the end_line? Actually, the problem says to insert between the start and end lines, so we keep the start and end lines and insert in between.
    # So we remove the lines from start_index+1 to end_index-1? But note: the start_line and end_line are part of the content and should remain.
    # We are going to remove the lines from start_index to end_index (so including the start and end lines) and then insert the extras_list and the empty lines (if any) in between.
    # But wait, the problem says: "insert extra lines between specified start and end lines", meaning we keep the start and end lines and insert in between.
    # So we should remove the lines between start and end (excluding the start and end lines) and then insert the extras_list and the empty lines (if any) in between.

    # Let's adjust: we want to keep the start_line and end_line, so we remove the lines from start_index+1 to end_index-1.
    # Then we insert the extras_list and if add_empty_lines is True, we insert two empty lines (one before and one after the extras_list) but note: the problem says "around", so we might insert two empty lines: one before the extras and one after.

    # However, note that the function might be called multiple times and we don't want to remove the start and end lines if they are part of the content we are replacing.

    # We are going to do:
    #   Remove the lines from start_index+1 to end_index-1 (if any)
    #   Then insert the extras_list and if add_empty_lines is True, insert two empty lines (one before and one after the extras_list) but note: the extras_list is a list of strings, so we are inserting a list of lines.

    # But wait, what if there are multiple occurrences? The problem does not specify, so we assume the first occurrence.

    # Steps:
    #   1. Remove the lines from start_index+1 to end_index-1 (if any) and replace with the extras_list and optionally empty lines.
    #   2. We must be cautious because the start_line and end_line might appear multiple times, but we are only replacing the first occurrence.

    # Let's extract the part to replace: from start_index+1 to end_index-1
    lines_to_remove = []
    if start_index + 1 <= end_index - 1:
        lines_to_remove = new_content[start_index+1:end_index]
    else:
        # If there are no lines between, then we just remove the start and end lines? But note: we are keeping the start and end lines.
        # Actually, we are only removing the lines between, so if there are no lines between, then we don't remove anything and just insert the extras_list (and empty lines if needed) in between.
        pass

    # Now, we remove the lines from start_index+1 to end_index-1 (if any) and then insert the extras_list and the empty lines (if any) at the position start_index+1.
    # We can do: remove the lines from start_index+1 to end_index-1, then insert the extras_list and the empty lines (if any) at start_index+1.

    # But note: the problem says to insert between the start and end lines, so we keep the start_line and end_line and insert in between.

    # We'll remove the lines from start_index+1 to end_index-1 (if any) and then insert the extras_list and the empty lines (if any) at start_index+1.

    # However, if we remove the lines between, then the start_index and end_index might shift? But we are doing it in one go.

    # We can do:
    #   Remove the lines from start_index+1 to end_index-1 (if any) and then insert the extras_list and the empty lines (if any) at start_index+1.

    # But note: the function might be called multiple times and we don't want to remove the start and end lines if they are part of the content we are replacing.

    # Let's break down:
    #   We have the original content, and we found the first occurrence of start_line and then the end_line after it.
    #   We want to keep the start_line and end_line, so we remove the lines in between (from start_index+1 to end_index-1) and replace with the extras_list and optionally two empty lines (if add_empty_lines is True).

    # However, note that the extras_list might contain the start_line or end_line? We don't want that. We are just inserting the list as is.

    # We'll do:
    #   Remove the lines from start_index+1 to end_index- (if any) and then insert:
    #       [prefix + line + suffix for line in extras_list] if add_empty_lines is False, then just the extras_list.
    #   But wait, the problem says the extra lines are formatted with a prefix and suffix. So we format each extra line with prefix and suffix.

    # However, note: the extras_list is provided as a list of strings, and we are to insert them with the given prefix and suffix.

    # But the problem does not specify if the formatting is applied to each line individually or if the entire list is formatted as a block.
    # The docstring says: "the extra lines are formatted with a prefix and suffix", meaning each line is formatted.

    # So we format each line in extras_list by prefix + line + suffix.

    # Now, if add_empty_lines is True, we want to insert two empty lines: one before and one after the inserted block.
    # But note: the inserted block is the list of formatted extra lines.

    # However, the problem says: "Optionally, empty lines can be added around the inserted extra lines." meaning before and after.

    # So the insertion would be:
    #   [start_line] + [formatted extra lines] + (if add_empty_lines: two empty lines) + [end_line]

    # But wait, what if the start_line and end_line are not unique? We are only replacing the first occurrence.

    # Let's code accordingly:

    # We remove the lines from start_index+1 to end_index-1 (if any) and then insert the formatted extras_list and optionally two empty lines.

    # We'll create a list for the inserted block
    inserted_block = []
    for line in extras_list:
        formatted_line = prefix + line + suffix
        inserted_block.append(formatted_line)

    # Now, if add_empty_lines is True, we add two empty lines (one before and one after the inserted_block)
    if add_empty_lines:
        inserted_block.insert(0, "")
        inserted_block.append("")

    # Now, we remove the lines from start_index+1 to end_index-1 (if any) and then insert the inserted_block at start_index+1.
    # We can do: new_content = new_content[:start_index+1] + inserted_block + new_content[end_index:]

    # But note: we are keeping the start_line and end_line, so we remove the lines between and then insert the inserted_block.

    # However, we must be cautious: the start_index and end_index are fixed, so we remove the lines from start_index+1 to end_index-1 and then insert the inserted_block at start_index+1.

    # But what if the start_line and end_line are not consecutive? We are removing everything between them.

    # Let's do it step by step:

    #   We have the original content, and we found the first occurrence of start_line at index `start_index` and the next occurrence of end_line at index `end_index`.
    #   We remove the lines from `start_index+1` to `end_index` (inclusive of the end_line? No, because we are keeping the end_line, so we remove from `start_index+1` to `end_index-1`).

    #   Then we insert the inserted_block at `start_index+1`.

    #   So the new content becomes:
    #       new_content[0:start_index+1] + inserted_block + new_content[end_index:]

    # But note: the end_line is still in the content at index `end_index`, and we are not removing it because we are only removing from `start_index+1` to `end_index-1`.

    # However, we must consider that the start_line and end_line might be part of a larger context and we are only replacing the first occurrence.

    # Let's code accordingly.

    # But note: the above approach only replaces the first occurrence. The problem does not specify multiple occurrences, so we assume one.

    # We'll remove the lines from start_index+1 to end_index-1 (if any) and then insert the inserted_block at start_index+1.

    # However, what if the start_line and end_line are not found? We already handled that by returning the original content.

    # Now, let's remove the lines between and insert the inserted_block.

    # We'll create a new list for the result
    result = new_content[:start_index+1]  # everything up to and including the start_line (but note: we are keeping the start_line, so we go up to index start_index, then we want to insert after start_index, so we take from 0 to start_index (inclusive) and then insert after start_index (at start_index+1)

    # Then we add the inserted_block
    result.extend(inserted_block)

    # Then we add the rest of the content from end_index onwards
    result.extend(new_content[end_index:])

    return result
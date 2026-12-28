def remove_binary_diffs(patch_text: str) -> str:
    lines = patch_text.splitlines()
    cleaned_lines = []
    i = 0
    while i < len(lines):
        if lines[i].startswith('diff --git'):
            cleaned_lines.append(lines[i])
            # Start of a diff block, we'll collect until we find a 'Binary files' line or until the diff block ends
            diff_block = [lines[i]]
            i += 1
            while i < len(lines) and not lines[i].startswith('diff --git'):
                diff_block.append(lines[i])
                i += 1
            # Check if the diff block contains a 'Binary files' line
            if any(line.startswith('Binary files') for line in diff_block):
                # Skip this entire binary diff block
                continue
            else:
                # Append the entire diff block to cleaned_lines
                cleaned_lines.extend(diff_block)
        else:
            # If not a diff block, just append the line and move to next
            cleaned_lines.append(lines[i])
            i += 1
    return '\n'.join(cleaned_lines)
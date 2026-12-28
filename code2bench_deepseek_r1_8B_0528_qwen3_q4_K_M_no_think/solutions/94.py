def align_first_line_to_second(code_string: str) -> str:
    lines = code_string.split('\n')
    non_empty_lines = [line for line in lines if line.strip() != '']
    if len(non_empty_lines) < 2:
        return code_string
    first_indent = len(non_empty_lines[0].lstrip())
    second_indent = len(non_empty_lines[1].lstrip())
    if first_indent == second_indent:
        return code_string
    new_lines = []
    for line in lines:
        stripped_line = line.lstrip()
        if stripped_line.strip() != '':
            new_indent = ' ' * second_indent
            new_line = stripped_line.replace(' ' * first_indent, new_indent)
            new_lines.append(new_line)
        else:
            new_lines.append(line)
    return '\n'.join(new_lines)
from typing import Optional

def extract_examples_section(docstring: Optional[str]) -> Optional[str]:
    if docstring is None or docstring.strip() == '':
        return None
    lines = docstring.split('\n')
    examples_found = False
    examples_lines = []
    for line in lines:
        stripped_line = line.lstrip()
        if stripped_line.startswith('Examples:'):
            examples_found = True
            examples_lines.append(line)
            continue
        if examples_found and (line.strip() == '' or (line.startswith(' ') or line.startswith('\t'))):
            examples_lines.append(line)
        else:
            if examples_found and (line.strip() != '' and not (line.startswith(' ') or line.startswith('\t')):
                examples_found = False
                break
    if examples_found:
        return '\n'.join(examples_lines)
    else:
        return None
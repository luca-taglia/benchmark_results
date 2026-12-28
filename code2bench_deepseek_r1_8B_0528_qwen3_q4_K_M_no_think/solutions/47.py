from typing import List

def remove_unindented_lines(
    code: str, protect_before: str, exceptions: List[str], trim_tails: List[str]
) -> str:
    lines = code.split('\n')
    result = []
    protect_mode = False
    for line in lines:
        stripped_line = line.lstrip()
        if not protect_mode:
            if stripped_line.startswith(protect_before):
                protect_mode = True
                result.append(line)
            elif any(line.startswith(ex) for ex in exceptions):
                result.append(line)
            else:
                if stripped_line:
                    # If the line is not empty and not protected, remove it
                    result.append('')
                else:
                    # If the line is empty, keep it
                    result.append('')
        else:
            # In protect mode, we don't remove lines until we hit a trim_tails condition
            if any(line.startswith(tr) for tr in trim_tails):
                # Once we hit a trim_tails line, we stop adding lines and break
                break
            else:
                result.append(line)
    return '\n'.join(result)
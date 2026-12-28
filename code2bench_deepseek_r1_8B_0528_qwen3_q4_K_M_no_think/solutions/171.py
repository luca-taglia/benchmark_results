from typing import List

def git_submodules_under_thirdparty(ls_stage_lines: List[str]) -> List[str]:
    thirdparty_submodules = []
    for line in ls_stage_lines:
        parts = line.split()
        if len(parts) >= 2 and parts[0] == '160000':
            path = parts[1]
            if path.startswith('thirdparty/'):
                # Extract the submodule name by splitting the path at the next '/'
                submodule_name = path.split('/')[1]
                thirdparty_submodules.append(submodule_name)
    unique_submodules = list(set(thirdparty_submodules))
    unique_submodules.sort()
    return unique_submodules
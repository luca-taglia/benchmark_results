from typing import List

def find_import_section_end(lines: List[str]) -> int:
    import_end_index = 0
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith('import ') or line.startswith('from '):
            import_end_index = i + 1
            i += 1
            continue
        elif '"""' in line or line.startswith('#') or line.strip() == '':
            i += 1
            continue
        else:
            break
    return import_end_index
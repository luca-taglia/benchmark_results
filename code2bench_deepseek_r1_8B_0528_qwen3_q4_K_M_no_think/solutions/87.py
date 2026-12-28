def enquote_executable(executable: str) -> str:
    if executable.startswith('/usr/bin/env '):
        parts = executable.split(' ', 1)
        quoted_part = '"' + parts[1] + '"'
        return executable.replace(parts[1], quoted_part)
    elif ' ' in executable:
        return '"' + executable + '"'
    else:
        return executable
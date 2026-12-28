def format_size(bytes_size: int) -> str:
    if bytes_size == 0:
        return "0.0 B"
    units = ["B", "KB", "MB", "GB", "TB"]
    base = 1024.0
    step = 0
    while bytes_size >= base:
        bytes_size /= base
        step += 1
    return f"{bytes_size:.1f} {units[step]}"
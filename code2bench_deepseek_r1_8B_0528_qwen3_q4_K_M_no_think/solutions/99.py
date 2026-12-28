def format_bytes_to_human_readable(bytes: int) -> str:
    if bytes < 1024:
        return f"{bytes} B"
    elif bytes < 1024 * 1024:
        kb = bytes / 1024
        return f"{kb:.2f} KB"
    elif bytes < 1024 * 1024 * 1024:
        mb = bytes / (1024 * 1024)
        return f"{mb:.2f} MB"
    elif bytes < 1024 * 1024 * 1024 * 1024:
        gb = bytes / (1024 * 1024 * 1024)
        return f"{gb:.2f} GB"
    else:
        tb = bytes / (1024 * 1024 * 1024 * 1024)
        return f"{tb:.2f} TB"
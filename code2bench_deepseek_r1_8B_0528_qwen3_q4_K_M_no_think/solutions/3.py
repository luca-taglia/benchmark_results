def _format_file_size(size_bytes: int) -> str:
    if size_bytes == 0:
        return "0 B"
    unit = "B"
    size = size_bytes
    while size >= 1024 and unit != "TB":
        size /= 1024
        unit = "KB" if unit == "B" else ("MB" if unit == "KB" else ("GB" if unit == "MB" else "TB"))
    if unit == "B":
        return f"{size_bytes:.0f} B"
    else:
        return f"{size:.1f} {unit}"
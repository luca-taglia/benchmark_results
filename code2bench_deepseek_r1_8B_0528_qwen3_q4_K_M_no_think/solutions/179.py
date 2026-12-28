def seconds_to_time_string(seconds: int) -> str:
    if seconds < 0:
        raise ValueError("seconds must be a non-negative integer")
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    parts = []
    if hours > 0:
        if hours == 1:
            parts.append("1 hr")
        else:
            parts.append(f"{hours} hrs")
    if minutes > 0:
        if minutes == 1:
            parts.append("1 min")
        else:
            parts.append(f"{minutes} mins")
    if secs > 0:
        if secs == 1:
            parts.append("1 sec")
        else:
            parts.append(f"{secs} secs")
    return ", ".join(parts)
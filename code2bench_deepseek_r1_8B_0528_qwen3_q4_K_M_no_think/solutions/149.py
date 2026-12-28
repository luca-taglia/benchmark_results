def format_timer(secs: float) -> str:
    if secs < 0:
        return ""
    if secs < 1:
        return "0 secs"
    minutes, seconds = divmod(secs, 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    if days > 0:
        return f"{int(days)} days"
    if hours > 0:
        return f"{int(hours)} hrs"
    if minutes > 0:
        return f"{int(minutes)} mins"
    return f"{int(seconds)} secs"
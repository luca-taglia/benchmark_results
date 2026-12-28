from typing import Optional

def format_media_duration(total_minutes: Optional[int]) -> str:
    if total_minutes is None:
        return "N/A"
    if not isinstance(total_minutes, int) or total_minutes < 0:
        raise ValueError("total_minutes must be a non-negative integer")
    hours = total_minutes // 60
    minutes = total_minutes % 60
    if hours == 0:
        if minutes == 0:
            return "0 minutes"
        elif minutes == 1:
            return "1 minute"
        else:
            return f"{minutes} minutes"
    elif hours == 1:
        if minutes == 0:
            return "1 hour"
        elif minutes == 1:
            return "1 hour and 1 minute"
        else:
            return "1 hour and {} minutes".format(minutes)
    else:
        if minutes == 0:
            return f"{hours} hours"
        elif minutes == 1:
            return f"{hours} hours and 1 minute"
        else:
            return f"{hours} hours and {minutes} minutes"
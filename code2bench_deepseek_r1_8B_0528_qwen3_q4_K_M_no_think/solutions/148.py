def time_to_24hrtime(hhmmss: str) -> str:
    if ':' not in hhmmss:
        return hhmmss
    if not (hhmmss.endswith('a') or hhmmss.endswith('p')):
        return hhmmss
    time_part, period = hhmmss[:-2], hhmmss[-2:].lower()
    if period not in ['am', 'pm']:
        return hhmmss
    hour_str, minute_str, second_str = time_part.split(':')
    hour = int(hour_str)
    if period == 'am':
        if hour == 12:
            hour = 0
        return f"{hour:02d}:{minute_str}:{second_str}"
    else:  # period == 'pm'
        if hour != 12:
            hour += 12
        return f"{hour:02d}:{minute_str}:{second_str}"
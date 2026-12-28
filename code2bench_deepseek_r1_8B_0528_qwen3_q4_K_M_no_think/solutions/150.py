def format_mins_timer(mins: float) -> str:
    try:
        mins = float(mins)
    except (TypeError, ValueError):
        return ""
    if mins == 0:
        return '0 min'
    hours = mins / 60
    days = hours / 24
    if days >= 1:
        formatted_days = format(days, '.2f')
        if '.' in formatted_days:
            formatted_days = formatted_days.rstrip('0').rstrip('.') if '.' in formatted_days else formatted_days
        return f"{formatted_days} days"
    elif hours >= 1:
        formatted_hours = format(hours, '.2f')
        if '.' in formatted_hours:
            formatted_hours = formatted_hours.rstrip('0').rstrip('.') if '.' in formatted_hours else formatted_hours
        return f"{formatted_hours} hrs"
    else:
        if mins.is_integer():
            mins = int(mins)
            return f"{mins} min"
        else:
            formatted_mins = format(mins, '.2f')
            return f"{formatted_mins} min"
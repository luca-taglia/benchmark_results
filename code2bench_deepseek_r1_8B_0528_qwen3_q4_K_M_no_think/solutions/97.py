def parse_interval(interval) -> int:
    if isinstance(interval, int):
        return interval
    elif isinstance(interval, str):
        interval = interval.strip().lower()
        if interval.endswith('h'):
            try:
                return int(interval[:-1]) * 3600
            except ValueError:
                raise ValueError("Invalid interval format")
        elif interval.endswith('m'):
            try:
                return int(interval[:-1]) * 60
            except ValueError:
                raise ValueError("Invalid interval format")
        elif interval.endswith('d'):
            try:
                return int(interval[:-1]) * 86400
            except ValueError:
                raise ValueError("Invalid interval format")
        else:
            try:
                return int(interval)
            except ValueError:
                raise ValueError("Invalid interval format")
    else:
        raise ValueError("Invalid interval type")
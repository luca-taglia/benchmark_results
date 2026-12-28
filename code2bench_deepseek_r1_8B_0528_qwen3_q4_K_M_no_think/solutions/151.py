def time_str_to_secs(time_str: str = None) -> int:
    if time_str is None or time_str == "":
        return 0
    time_str = time_str.lower()
    if "sec" in time_str or "second" in time_str:
        try:
            num = int(time_str.replace("sec", "").replace("second", ""))
            return num
        except ValueError:
            return 0
    elif "min" in time_str or "minute" in time_str:
        try:
            num = int(time_str.replace("min", "").replace("minute", ""))
            return num * 60
        except ValueError:
            return 0
    elif "hrs" in time_str or "hour" in time_str:
        try:
            num = int(time_str.replace("hrs", "").replace("hour", "").replace("hours", ""))
            return num * 3600
        except ValueError:
            return 0
    else:
        return 0
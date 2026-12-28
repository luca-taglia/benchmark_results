def _calculate_temporal_balance(recent: int, evergreen: int) -> str:
    total = recent + evergreen
    if total == 0:
        return 'unknown'
    ratio = recent / total
    if ratio > 0.7:
        return 'recent_heavy'
    elif ratio < 0.3:
        return 'evergreen_heavy'
    else:
        return 'balanced'
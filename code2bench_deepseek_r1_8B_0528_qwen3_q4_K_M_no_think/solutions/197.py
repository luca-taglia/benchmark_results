def _is_gap_high_quality(gap: str) -> bool:
    gap_stripped = gap.strip()
    if len(gap_stripped) < 10:
        return False
    if gap_stripped in ['general', 'overview']:
        return False
    words = gap_stripped.split()
    if len(words) < 3:
        return False
    return True
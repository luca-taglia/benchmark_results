def fix_fracs(string: str) -> str:
    import re
    pattern = r'\\frac([^{}]*)([^{}]*)([^{}]*)'
    def replace(match):
        num = match.group(1)
        den = match.group(2)
        rest = match.group(3)
        if len(num) == 0 or len(den) == 0:
            return match.group(0)
        if '{' in num or '}' in num or '{' in den or '}' in den:
            return match.group(0)
        return f'\\frac{{{num}}}{{{den}}}}{rest}' if rest else f'\\frac{{{num}}}{{{den}}}'
    return re.sub(pattern, replace, string)
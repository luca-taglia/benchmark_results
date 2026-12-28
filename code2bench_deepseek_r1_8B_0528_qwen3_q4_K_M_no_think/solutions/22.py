def fix_sqrt(string: str) -> str:
    import re
    # This regex matches the pattern of \\sqrt without braces around the argument.
    # It captures the content inside the sqrt and ensures it's enclosed in braces.
    pattern = r'\\sqrt(\s*)([^{]+)(\s*)'
    # We'll replace any occurrence that doesn't have braces around the argument.
    # The replacement will be: \\sqrt{<captured content without the optional whitespace>}
    # We use the same captured content but remove the optional whitespace around it.
    fixed_string = re.sub(pattern, r'\\sqrt{\2}', string)
    return fixed_string
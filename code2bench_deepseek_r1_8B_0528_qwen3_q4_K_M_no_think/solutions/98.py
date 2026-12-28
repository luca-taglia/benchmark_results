def format_dict_to_string(data: dict, indent_level: int = 0, use_colon: bool = True) -> str:
    if not isinstance(data, dict):
        return str(data)
    
    lines = []
    for key, value in data.items():
        if isinstance(value, dict):
            # If the value is a dictionary, recursively format it with increased indentation
            formatted_value = format_dict_to_string(value, indent_level + 1, use_colon)
            # Format the key-value pair with the current indentation and then the formatted value
            line = f"{'  ' * indent_level}{key}: {{\n{'  ' * (indent_level + 1)}{formatted_value}\n{'  ' * indent_level}}}"
            lines.append(line)
        else:
            # For non-dictionary values, just format the key-value pair
            if use_colon:
                line = f"{'  ' * indent_level}{key}: {value}"
            else:
                line = f"{'  ' * indent_level}{key} {value}"
            lines.append(line)
    
    return "\n".join(lines)
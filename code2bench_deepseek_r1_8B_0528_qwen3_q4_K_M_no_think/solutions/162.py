from typing import Dict, Any

def parse_prompt_line(line: str) -> Dict[str, Any]:
    """Parse a prompt line into a dictionary of argument overrides.

    This function takes a single line of text, typically representing a prompt with optional
    arguments, and parses it into a dictionary where the keys are argument names and the values
    are the corresponding overrides. The prompt line is expected to follow a specific format where
    the main prompt is followed by any number of arguments prefixed with '--'.

    Args:
        line (str): A string representing the prompt line with optional arguments.

    Returns:
        Dict[str, Any]: A dictionary containing the parsed prompt and any argument overrides.
    """
    parts = line.split()
    prompt = parts[0]
    args_dict = {'prompt': prompt}
    
    for part in parts[1:]:
        if part.startswith('--'):
            arg_name = part[2:]
            # Check if the part has a value
            if '=' in part:
                key, value_str = part[2:].split('=', 1)
                try:
                    # Try to convert to int or float, otherwise leave as string
                    if value_str.isdigit():
                        args_dict[key] = int(value_str)
                    elif value_str.replace('.', '', 1).isdigit():
                        args_dict[key] = float(value_str)
                    else:
                        args_dict[key] = value_str
                except ValueError:
                    args_dict[key] = value_str
            else:
                # If there's no value, then it's a flag without value, but we don't handle that in this function
                # According to the docstring, the function expects arguments with values, so we skip or treat as string?
                # Since the example doesn't show flags without values, we'll treat the entire part (without --) as the key and set to None or empty string?
                # But the docstring doesn't specify, so let's assume that every -- argument has a value (as per examples)
                # We'll set it to an empty string or None? Let's set to None for now, but note that the examples don't have such case.
                args_dict[arg_name] = None
    
    return args_dict
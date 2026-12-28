def format_llm_error_message(model_name: str, error_str: str) -> str:
    # Split the error string into lines
    lines = error_str.split('\n')
    # Extract the first line which usually contains the error type
    error_type = lines[0].strip()
    # Create a user-friendly message
    message = f"Error occurred in {model_name}: {error_type}"
    return message
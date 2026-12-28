def normalize_model_name(model: str) -> str:
    model = model.lower()
    if model.startswith("claude-"):
        parts = model.split('-')
        if len(parts) >= 2:
            version_part = parts[1]
            if version_part == '3' or version_part.startswith('3-'):
                model = 'claude-3'
            elif version_part == '3.5':
                model = 'claude-3-5'
            elif version_part == '3.0':
                model = 'claude-3'
            else:
                model = model
        else:
            model = model
    elif model.startswith("sonnet-"):
        parts = model.split('-')
        if len(parts) >= 2:
            version_part = parts[1]
            if version_part == '4' or version_part.startswith('4-'):
                model = 'sonnet-4'
            else:
                model = model
        else:
            model = model
    elif model.startswith("haiku-"):
        parts = model.split('-')
        if len(parts) >= 2:
            version_part = parts[1]
            if version_part == '4' or version_part.startswith('4-'):
                model = 'haiku-4'
            else:
                model = model
        else:
            model = model
    elif model.startswith("opus-"):
        parts = model.split('-')
        if len(parts) >= 2:
            version_part = parts[1]
            if version_part == '4' or version_part.startswith('4-'):
                model = 'opus-4'
            else:
                model = model
        else:
            model = model
    else:
        model = model
    return model
def fuzzy_match(prediction: str, reference: str) -> bool:
    # Condition 1: Exact match
    if prediction == reference:
        return True

    # Condition 2: Parentheses match
    if prediction.startswith('(') and prediction.endswith(')'):
        if reference == prediction[1:-1]:
            return True
    elif reference.startswith('(') and reference.endswith(')'):
        if prediction == reference[1:-1]:
            return True

    # Condition 3: Number match
    try:
        pred_num = float(prediction)
        ref_num = float(reference)
        if abs(pred_num - ref_num) < 1e-6:
            return True
    except ValueError:
        pass

    # Condition 4: Quote match
    if prediction.replace("'", "") == reference.replace("'", ""):
        return True

    # Condition 5: Bracket match
    if prediction.startswith('[') and prediction.endswith(']'):
        if reference == prediction[1:-1]:
            return True
    elif reference.startswith('[') and reference.endswith(']'):
        if prediction == reference[1:-1]:
            return True

    # Condition 6: Question mark match
    if prediction.endswith('?'):
        if reference == prediction[:-1]:
            return True
    elif reference.endswith('?'):
        if prediction == reference[:-1]:
            return True

    return False
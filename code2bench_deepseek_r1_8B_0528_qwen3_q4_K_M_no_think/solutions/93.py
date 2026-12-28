def remove_mnemonic_marker(label: str) -> str:
    result = []
    i = 0
    while i < len(label):
        if label[i] == '&' and i + 1 < len(label) and label[i+1] == '&':
            result.append('&&')
            i += 2
        elif label[i] == '&':
            i += 1  # Skip the accelerator marker
        else:
            result.append(label[i])
            i += 1
    return ''.join(result)
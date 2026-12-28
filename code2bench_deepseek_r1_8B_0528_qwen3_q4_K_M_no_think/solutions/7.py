def strip_latex(response: str) -> str:
    if response.startswith('$') and response.endswith('$'):
        return response[1:-1]
    elif response.startswith('\\boxed{') and response.endswith('}'):
        return response[7:-1]
    elif response.startswith('\\text{') and response.endswith('}'):
        return response[6:-1]
    elif response.startswith('\\texttt{') and response.endswith('}'):
        return response[7:-1]
    else:
        return response
def replace_symbols(text: str, lang: str = "en") -> str:
    replacements = {
        "en": {
            "&": "  and  ",
            "'": " ",
            "-": " ",
            ";": " ",
            ":": " "
        },
        "fr": {
            "&": "  et  ",
            "'": " ",
            "-": " ",
            ";": " ",
            ":": " "
        },
        "pt": {
            "&": "  e  ",
            "'": " ",
            "-": " ",
            ";": " ",
            ":": " "
        },
        "ca": {
            "&": "  i  ",
            "'": " ",
            "-": " ",
            ";": " ",
            ":": " "
        },
        "es": {
            "&": " y ",
            "'": " ",
            "-": " ",
            ";": " ",
            ":": " "
        }
    }
    if lang not in replacements:
        return text
    
    replacement_dict = replacements[lang]
    for symbol, replacement in replacement_dict.items():
        text = text.replace(symbol, replacement)
    return text
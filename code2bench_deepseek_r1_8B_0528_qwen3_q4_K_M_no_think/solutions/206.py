from typing import List

def _format_models(models: List[str]) -> str:
    if len(models) == 0:
        return "No models"
    elif len(models) == 1:
        return models[0]
    elif len(models) == 2 or len(models) == 3:
        return "\n".join([f"* {model}" for model in models])
    else:
        return "\n".join([f"* {model}" for model in models[:2]]) + f"\nand {len(models) - 2} more"
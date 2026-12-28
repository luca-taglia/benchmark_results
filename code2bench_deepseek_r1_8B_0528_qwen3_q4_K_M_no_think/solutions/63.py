from typing import Dict, Any

def format_metrics_safe(metrics: Dict[str, Any]) -> str:
    if not metrics:
        return ""
    formatted_parts = []
    for key, value in metrics.items():
        if isinstance(value, (int, float)):
            formatted_parts.append(f"{key}={value:.4f}")
        else:
            formatted_parts.append(f"{key}={value}")
    return ", ".join(formatted_parts)
from typing import Dict, Any

def format_improvement_safe(parent_metrics: Dict[str, Any], child_metrics: Dict[str, Any]) -> str:
    if not parent_metrics or not child_metrics:
        return ""
    
    improvements = []
    for metric in parent_metrics.keys() & child_metrics.keys():
        parent_value = parent_metrics[metric]
        child_value = child_metrics[metric]
        if isinstance(parent_value, (int, float)) and isinstance(child_value, (int, float)):
            diff = child_value - parent_value
            if diff != 0:
                sign = '+' if diff > 0 else '-'
                improvements.append(f"{metric}={sign}{abs(diff):.4f}")
    
    if improvements:
        return ', '.join(improvements)
    else:
        return ""
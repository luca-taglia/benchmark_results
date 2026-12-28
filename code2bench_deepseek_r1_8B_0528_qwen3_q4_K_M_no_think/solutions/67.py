from typing import List, Dict

def group_metrics_with_subprefixes(metrics: List[str]) -> Dict:
    # Separate metrics into those without '/' and those with '/'
    direct = []
    nested = []
    for metric in metrics:
        if '/' not in metric:
            direct.append(metric)
        else:
            nested.append(metric)
    
    # Group nested metrics by their top-level prefix
    nested_dict = {}
    for metric in nested:
        parts = metric.split('/')
        if len(parts) >= 2:
            prefix = parts[0]
            subprefix = '/'.join(parts[1:])
            if prefix not in nested_dict:
                nested_dict[prefix] = []
            nested_dict[prefix].append(subprefix)
    
    # Sort the direct metrics alphabetically
    direct_sorted = sorted(direct)
    
    # If there are no direct metrics, we don't include the "charts" group
    if direct_sorted:
        result = {
            "charts": {
                "direct_metrics": direct_sorted,
                "subgroups": {}
            }
        }
    else:
        result = {}
    
    # For each top-level prefix in nested_dict, create a subgroup structure
    for prefix, submetrics in nested_dict.items():
        # Sort the submetrics alphabetically
        submetrics_sorted = sorted(submetrics)
        result[prefix] = {
            "direct_metrics": [],
            "subgroups": {metric: [] for metric in submetrics_sorted}
        }
    
    return result
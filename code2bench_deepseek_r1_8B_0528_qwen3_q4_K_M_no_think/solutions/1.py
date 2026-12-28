from typing import List, Dict

def collect_all_selected_models(llm_configs: List[Dict]) -> List[str]:
    seen = set()
    unique_models = []
    for config in llm_configs:
        if 'models' in config and config['models']:
            models_str = config['models']
            # Split the string by commas and strip whitespace from each part
            models_list = [model.strip() for model in models_str.split(',')]
            for model in models_list:
                if model not in seen:
                    seen.add(model)
                    unique_models.append(model)
    return unique_models
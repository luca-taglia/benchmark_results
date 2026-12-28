from typing import Dict, List, Any

def get_termination_value(item: Dict[str, Any]) -> str:
    if 'termination' in item:
        return item['termination']
    if 'messages' in item and item['messages']:
        last_message = item['messages'][-1]
        if 'content' in last_message:
            content = last_message['content']
            if 'max_turns_reached' in content:
                return 'max_turns_reached'
            if 'max_tokens_reached' in content:
                return 'max_tokens_reached'
            if '<answer>' in content and '</answer>' in content:
                return 'answered'
    return 'unknown'
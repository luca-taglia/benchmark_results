from typing import List, Dict

def _validate_messages(messages: List[Dict[str, str]]) -> bool:
    if not messages:
        return False
    first_message = messages[0]
    if first_message.get('role') != 'system':
        return False
    if 'content' not in first_message or not isinstance(first_message['content'], str):
        return False
    for message in messages:
        if 'role' not in message or not isinstance(message['role'], str):
            return False
        if 'content' not in message or not isinstance(message['content'], str):
            return False
        if message['role'] not in ['system', 'user', 'assistant']:
            return False
    return True
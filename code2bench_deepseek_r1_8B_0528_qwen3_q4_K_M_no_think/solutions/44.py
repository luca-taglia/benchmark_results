from typing import List, Dict

def _messages_to_steps(messages: List[Dict]) -> List[List[Dict]]:
    """Group messages into "steps" based on user interactions.

    This function processes a list of message dictionaries and groups them into steps, 
    where each step ends with a user message. This mimics the pagination behavior seen in the UI.

    Args:
        messages (List[Dict]): A list of message dictionaries, where each dictionary contains 
            at least a 'role' key indicating the sender (e.g., 'user' or 'assistant').

    Returns:
        List[List[Dict]]: A list of steps, where each step is a list of message dictionaries. 
        Each step ends with a user message, and all messages following a user message (until the 
        next user message) are grouped into the same step.
    """
    steps = []
    current_step = []
    
    for message in messages:
        current_step.append(message)
        if message.get('role') == 'user':
            steps.append(current_step)
            current_step = []
    
    if current_step:
        steps.append(current_step)
    
    return steps
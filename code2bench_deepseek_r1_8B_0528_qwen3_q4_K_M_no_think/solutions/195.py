from typing import Dict

def _rule_based_analysis(previous_text: str, current_text: str) -> Dict[str, float]:
    """Performs a rule-based analysis on the transition between two text segments.

    This function evaluates the flow, consistency, and progression between a previous text segment and a current text segment based on specific linguistic rules.

    Args:
        previous_text (str): The text segment that precedes the current segment.
        current_text (str): The text segment being analyzed.

    Returns:
        Dict[str, float]: A dictionary containing the scores for flow, consistency, and progression.
    """
    # Initialize scores
    flow_score = 0.0
    consistency_score = 0.0
    progression_score = 0.0

    # Rule for flow: previous text ends with a sentence-ending punctuation
    if previous_text and previous_text[-1] in '.!?':
        flow_score += 0.1

    # Rule for progression: current text contains progression keywords
    progression_keywords = ['therefore', 'next', 'consequently', 'thus', 'hence']
    current_lower = current_text.lower()
    for keyword in progression_keywords:
        if keyword in current_lower:
            progression_score += 0.2

    # Rule for consistency: current text is longer than 120 words
    words = current_text.split()
    if len(words) > 120:
        consistency_score += 0.1

    # Rule for flow: current text contains flow keywords
    flow_keywords = ['however', 'but', 'yet', 'despite', 'although', 'whereas']
    for keyword in flow_keywords:
        if keyword in current_lower:
            flow_score += 0.1

    # Cap the scores at 1.0
    flow_score = min(flow_score, 1.0)
    consistency_score = min(consistency_score, 1.0)
    progression_score = min(progression_score, 1.0)

    return {'flow': flow_score, 'consistency': consistency_score, 'progression': progression_score}
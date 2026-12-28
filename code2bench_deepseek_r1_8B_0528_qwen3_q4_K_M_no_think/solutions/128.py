from typing import List, Dict, Any

def format_transcript(transcript: List[Dict[str, Any]]) -> str:
    if not transcript:
        return "(empty)"
    output_lines = []
    for turn in transcript:
        round_num = turn.get('round')
        agent_id = turn.get('agent_id')
        role = turn.get('role')
        argument = turn.get('argument')
        answer = turn.get('answer')
        if round_num is None or agent_id is None or role is None:
            raise ValueError("Each turn dictionary must contain 'round', 'agent_id', and 'role'")
        line = f"[Round {round_num}] Agent#{agent_id} ({role})"
        output_lines.append(line)
        if argument is not None:
            output_lines.append(f"Argument: {argument}")
        if answer is not None:
            output_lines.append(f"Answer: {answer}")
    return "\n".join(output_lines)
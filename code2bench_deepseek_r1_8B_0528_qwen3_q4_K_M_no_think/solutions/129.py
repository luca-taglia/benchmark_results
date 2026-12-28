from typing import List, Dict, Any

def collect_last_round_candidates(transcript: List[Dict[str, Any]], num_agents: int, last_round_index: int) -> List[Dict[str, Any]]:
    # Initialize a list to store the last round candidates for each agent
    last_round_candidates = []
    
    # Iterate over each agent from 0 to num_agents-1
    for agent_id in range(num_agents):
        # Filter the transcript to get the last round's records for this agent
        last_round_records = [record for record in transcript if record['agent_id'] == agent_id and record['round'] == last_round_index]
        
        # If there are multiple records for the same agent in the last round, take the last one
        if last_round_records:
            last_record = last_round_records[-1]
            # Try to get the 'answer' field, if it's empty or invalid, use the 'argument' field
            if 'answer' in last_record and last_record['answer']:
                text = last_record['answer']
            elif 'argument' in last_record and last_record['argument']:
                text = last_record['argument']
            else:
                # If both are empty or invalid, skip this agent
                continue
            # Append the agent_id and the text to the result
            last_round_candidates.append({'agent_id': agent_id, 'text': text})
        else:
            # If no record for this agent in the last round, skip
            continue
    
    return last_round_candidates
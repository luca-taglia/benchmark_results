from typing import List, Dict, Any

def collect_round_candidates(transcript: List[Dict[str, Any]], num_agents: int, round_index: int) -> List[Dict[str, str]]:
    candidates = []
    for agent_id in range(num_agents):
        # Find the record for this agent in the specified round
        agent_record = None
        for record in transcript:
            if record['agent_id'] == agent_id and record['round'] == round_index:
                agent_record = record
                break
        
        # If no record found, skip this agent
        if agent_record is None:
            continue
        
        # Prioritize 'answer', then 'argument'
        text = agent_record.get('answer', '')
        if not text:
            text = agent_record.get('argument', '')
        
        # Only add if text is non-empty
        if text:
            candidates.append({'agent_id': agent_id, 'text': text})
    
    return candidates
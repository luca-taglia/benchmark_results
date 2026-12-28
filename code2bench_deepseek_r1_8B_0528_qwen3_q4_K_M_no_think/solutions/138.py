from typing import Dict

def _compact_signals(signals_by_ticker: Dict[str, Dict]) -> Dict[str, Dict]:
    compacted_signals = {}
    for ticker, agents in signals_by_ticker.items():
        valid_agents = {}
        for agent_name, agent_payload in agents.items():
            # Check if the agent has either 'sig' or 'signal' and either 'conf' or 'confidence'
            if 'sig' in agent_payload or 'signal' in agent_payload:
                if 'conf' in agent_payload or 'confidence' in agent_payload:
                    # Keep only the essential fields: 'sig' and 'conf' (or 'signal' and 'confidence')
                    compacted_agent = {}
                    if 'sig' in agent_payload:
                        compacted_agent['sig'] = agent_payload['sig']
                    else:
                        compacted_agent['signal'] = agent_payload['signal']
                    if 'conf' in agent_payload:
                        compacted_agent['conf'] = agent_payload['conf']
                    else:
                        compacted_agent['confidence'] = agent_payload['confidence']
                    valid_agents[agent_name] = compacted_agent
        # If there are valid agents, map the ticker to the valid_agents dict, otherwise to empty dict
        if valid_agents:
            compacted_signals[ticker] = valid_agents
        else:
            compacted_signals[ticker] = {}
    return compacted_signals
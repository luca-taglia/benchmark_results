from typing import Dict

def calculate_best_pass_at_1(query_results: Dict[str, Dict[str, str]]) -> float:
    round_correct = {"round1": 0, "round2": 0, "round3": 0}
    total_queries = len(query_results)
    
    for query_id, results in query_results.items():
        for round_name, result in results.items():
            if result == "Correct":
                round_correct[round_name] += 1
    
    best_round = max(round_correct, key=round_correct.get)
    best_rate = round_correct[best_round] / total_queries * 100
    
    return round(best_rate, 2)
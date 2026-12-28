from typing import Dict

def calculate_avg_pass_at_3(query_results: Dict[str, Dict[str, str]]) -> float:
    total_queries = len(query_results)
    if total_queries == 0:
        return 0.0
    
    correct_round1 = 0
    correct_round2 = 0
    correct_round3 = 0
    
    for query in query_results:
        results = query_results[query]
        if results['round1'] == 'Correct':
            correct_round1 += 1
        if results['round2'] == 'Correct':
            correct_round2 += 1
        if results['round3'] == 'Correct':
            correct_round3 += 3  # We are counting the third round as well, but note: the example doesn't use weighting by round, so we just count each round separately and then average the three rounds equally.
    
    # Now, we have the count of correct answers for each round.
    avg_round1 = correct_round1 / total_queries * 100
    avg_round2 = correct_round2 / total_queries * 100
    avg_round3 = correct_round3 / total_queries * 100
    
    # Then, we average these three averages.
    overall_avg = (avg_round1 + avg_round2 + avg_round3) / 3
    
    # Round to two decimal places.
    return round(overall_avg, 2)
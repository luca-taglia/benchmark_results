def _heuristic_transition(previous_text: str, current_heading: str) -> str:
    # Check the last 240 characters of previous_text
    last_chars = previous_text[-240:] if len(previous_text) > 240 else previous_text
    
    # Define keywords and their corresponding transition sentences
    problem_keywords = ["problem", "issue", "challenge"]
    solution_keywords = ["solution", "approach", "method"]
    important_keywords = ["important", "crucial", "essential"]
    
    # Check for problem-related keywords
    if any(keyword in last_chars.lower() for keyword in problem_keywords):
        return f"After addressing the {problem_keywords[0]} we've discussed, let's explore the solutions for {current_heading}."
    
    # Check for solution-related keywords
    elif any(keyword in last_chars.lower() for keyword in solution_keywords):
        return f"Building on the {solution_keywords[0]} we've outlined, the next step in {current_heading} is to delve deeper into its implementation."
    
    # Check for important-related keywords
    elif any(keyword in last_chars.lower() for keyword in important_keywords):
        return f"As we've emphasized the importance of the previous topic, now we turn our attention to {current_heading} to continue building on this foundation."
    
    # If none of the keywords are found, use a generic transition
    else:
        return f"Now that we've covered the previous content, let's move on to {current_heading}."
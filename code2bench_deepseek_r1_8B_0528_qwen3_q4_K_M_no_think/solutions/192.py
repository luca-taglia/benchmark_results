from typing import Dict, Any

def _format_platform_constraints(platform: str, platform_adaptation: Dict[str, Any]) -> str:
    constraints = []
    
    # Step 1: Extract content format rules and engagement patterns
    if platform_adaptation:
        content_format_rules = platform_adaptation.get('content_format_rules', {})
        engagement_patterns = platform_adaptation.get('engagement_patterns', {})
        
        # Step 2: Append constraints from content_format_rules
        if 'character_limit' in content_format_rules:
            constraints.append(f"Character limit: {content_format_rules['character_limit']} characters")
        if 'optimal_length' in content_format_rules:
            constraints.append(f"Optimal length: {content_format_rules['optimal_length']} characters")
        
        # Step 3: Append constraints from engagement_patterns
        if 'posting_frequency' in engagement_patterns:
            constraints.append(f"Posting frequency: {engagement_patterns['posting_frequency']} posts per day")
    
    # Step 4: Add platform-specific constraints
    if platform == 'twitter':
        constraints.append("Platform: Twitter")
        constraints.append("Constraint: Keep posts concise and engaging")
    elif platform == 'linkedin':
        constraints.append("Platform: LinkedIn")
        constraints.append("Constraint: Maintain professional tone and include relevant hashtags")
    elif platform == 'blog':
        constraints.append("Platform: Blog")
        constraints = [
            "Constraint: Use clear headings and subheadings",
            "Constraint: Include a table of contents if the article is long",
            "Constraint: Optimize for SEO by including keywords in the title and body"
        ]
    else:
        constraints.append("Platform: Unknown")
        constraints.append("Constraint: Use standard platform optimization")
    
    # Format the constraints string
    if constraints:
        return '\n'.join('- ' + c for c in constraints)
    else:
        return '- Standard platform optimization'
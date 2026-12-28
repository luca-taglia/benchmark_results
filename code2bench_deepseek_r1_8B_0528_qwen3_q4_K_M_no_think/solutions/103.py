def _optimize_prompt_for_imagen(prompt: str) -> str:
    # Remove Gemini-specific formatting
    prompt = prompt.replace('Enhanced prompt:', '').replace('Aspect ratio:', '')
    # Clean up extra whitespace by joining the prompt into a single line
    prompt = ' '.join(prompt.split())
    # Add specific enhancements based on keywords
    if 'linkedin' in prompt.lower():
        prompt = prompt + ' --style_type photorealistic --color palette1'
    elif 'technology' in prompt.lower():
        prompt = prompt + ' --style_type photorealistic --realistic_objects'
    # Truncate to 480 tokens if necessary
    tokens = prompt.split()
    if len(tokens) > 480:
        prompt = ' '.join(tokens[:480])
    return prompt
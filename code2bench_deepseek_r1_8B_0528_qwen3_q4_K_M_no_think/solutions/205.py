def _strip_existing_semantic_index(content: str) -> str:
    lines = content.split('\n')
    in_semantic_index = False
    result = []
    for line in lines:
        if line.startswith('## SEMANTIC INDEX'):
            in_semantic_index = True
        elif line.startswith('##'):
            in_semantic_index = False
        else:
            if not in_semantic_index:
                result.append(line)
    return '\n'.join(result)
from typing import List

def _filter_invalid_triples(triples: List[List[str]]) -> List[List[str]]:
    filtered = []
    for triple in triples:
        if len(triple) != 3:
            continue
        valid = True
        for element in triple:
            if not isinstance(element, str) or element.strip() == '':
                valid = False
                break
        if valid:
            # Check for duplicates by comparing with existing filtered list
            if triple not in filtered:
                # Convert each element to string and strip whitespace
                new_triple = [str(element).strip() for element in triple]
                filtered.append(new_triple)
    return filtered
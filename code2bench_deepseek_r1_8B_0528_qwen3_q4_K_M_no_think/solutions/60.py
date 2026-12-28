from typing import List

def parse_topics_string(topics_string: str) -> List[str]:
    if not topics_string or topics_string.isspace():
        return []
    topics = topics_string.split(',')
    unique_topics = []
    seen = set()
    for topic in topics:
        stripped_topic = topic.strip()
        if stripped_topic not in seen:
            seen.add(stripped_topic)
            unique_topics.append(stripped_topic)
    return unique_topics
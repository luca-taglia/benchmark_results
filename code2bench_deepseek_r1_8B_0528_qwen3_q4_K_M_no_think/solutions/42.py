def count_valid_tags(text: str, tag: str) -> int:
    count = 0
    start_tag = f"<{tag}>"
    end_tag = f"</{tag}>"
    start_index = 0
    while start_index < len(text):
        start_index = text.find(start_tag, start_index)
        if start_index == -1:
            break
        end_index = text.find(end_tag, start_index + len(start_tag))
        if end_index != -1 and end_index < len(text):
            count += 1
            start_index = end_index + len(end_tag)
        else:
            start_index += 1
    return count
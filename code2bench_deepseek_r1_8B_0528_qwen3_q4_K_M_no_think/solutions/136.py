from typing import Any, List, Dict

def _reformat_messages(
    messages: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """
    Reformat the content to be compatible with HuggingFaceTokenCounter.

    This function processes a list of messages and converts multi-part text content into a single string when all parts are plain text. This is necessary for compatibility with HuggingFaceTokenCounter, which expects simple string content rather than structured content with multiple parts.

    Args:
        messages (list[dict[str, Any]]): 
            A list of message dictionaries where each message may contain a "content" field. The content can be either:
            - A string (unchanged)
            - A list of content items, where each item is a dict that may contain "text", "type", and other fields.

    Returns:
        list[dict[str, Any]]: 
            A list of reformatted messages. For messages where all content items are plain text (have "text" field and either no "type" field or "type" == "text"), the content list is converted to a single newline-joined string. Other messages remain unchanged.

    Example:
        .. code-block:: python

            # Case 1: All text content - will be converted
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"text": "Hello", "type": "text"},
                        {"text": "World", "type": "text"}
                    ]
                }
            ]
            result = _reformat_messages(messages)
            print(result[0]["content"])
            # Output: "Hello\nWorld"

            # Case 2: Mixed content - will remain unchanged
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"text": "Hello", "type": "text"},
                        {"image_url": "...", "type": "image"}
                    ]
                }
            ]

            result = _reformat_messages(messages)  # remain unchanged
            print(type(result[0]["content"]))
            # Output: <class 'list'>
    """
    # If the content is already a string, leave it unchanged.
    # Otherwise, if it's a list, check if all items are plain text.
    # For each message, check the content field.
    # If content is a string, leave it as is.
    # If content is a list, then check each item in the list:
    #   - If the item is a dict and has a "text" key, and optionally a "type" key that is either missing or "text", then it's considered plain text.
    #   - Otherwise, it's not plain text and we leave the list unchanged.
    # We'll create a new list for the reformatted messages.
    reformatted_messages = []
    for msg in messages:
        # If the content is a string, keep it.
        if isinstance(msg['content'], str):
            reformatted_messages.append(msg)
        else:
            # If content is a list, we need to check each item.
            content_list = msg['content']
            # We'll assume that if any item is not plain text, we leave the list unchanged.
            # But if all items are plain text, we join them with newlines.
            plain_text_only = True
            for item in content_list:
                if not isinstance(item, dict):
                    plain_text_only = False
                    break
                # Check if the item has a "text" key and optionally a "type" key that is either missing or "text"
                if 'text' not in item or (hasattr(item, 'type') and item['type'] != 'text'):
                    plain_text_only = False
                    break
            if plain_text_only:
                # Join all the text parts with newlines
                text_parts = [item['text'] for item in content_list]
                new_content = '\n'.join(text_parts)
                # Create a new message with the string content
                new_msg = msg.copy()
                new_msg['content'] = new_content
                reformatted_messages.append(new_msg)
            else:
                # If not all are plain text, keep the original message
                reformatted_messages.append(msg)
    return reformatted_messages
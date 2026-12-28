from typing import List, Dict, Any, Union

def extract_content_string(content: Union[str, List[Union[str, Dict[str, Any]]], Any]) -> str:
    if isinstance(content, str):
        return content
    elif isinstance(content, list):
        result_parts = []
        for item in content:
            if isinstance(item, str):
                result_parts.append(item)
            elif isinstance(item, dict):
                # Check for 'type' key to determine the structure
                if 'type' in item:
                    item_type = item['type']
                    if item_type == 'text' and 'text' in item:
                        result_parts.append(item['text'])
                    elif item_type == 'tool_use' and 'name' in item:
                        result_parts.append(f'[Tool: {item["name"]}]')
                    else:
                        # For other types, we might just use the string representation of the dict
                        result_parts.append(str(item))
                else:
                    # If it's a dict but doesn't have 'type', check for 'name' or other keys?
                    # The docstring doesn't specify, so we'll use the string representation
                    result_parts.append(str(item))
        return ' '.join(result_parts)
    else:
        # For any other type, convert to string
        return str(content)
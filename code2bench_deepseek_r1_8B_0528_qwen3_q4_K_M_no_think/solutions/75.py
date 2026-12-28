from typing import Dict, Any

def trim_schema(schema: Dict[str, Any]) -> Dict[str, Any]:
    """Transforms a JSON Schema from MCP format into Harmony's variant.

    This function processes a given JSON Schema dictionary to conform to Harmony's specific requirements. It performs the following transformations:
    1. Removes the 'title' key if present.
    2. Removes the 'default' key if its value is None.
    3. Converts the 'anyOf' key into a 'type' key, combining the types from the 'anyOf' array while excluding the 'null' type.
    4. Recursively processes nested 'properties' to apply the same transformations.

    Args:
        schema (dict): The JSON Schema dictionary to be transformed.

    Returns:
        dict: The transformed JSON Schema dictionary conforming to Harmony's variant.
    """
    if not isinstance(schema, dict):
        return schema

    # Remove 'title' key if present
    if 'title' in schema:
        del schema['title']

    # Remove 'default' key if its value is None
    if 'default' in schema and schema['default'] is None:
        del schema['default']

    # If 'anyOf' is present, convert it to a 'type' key by combining the types from the 'anyOf' array, excluding 'null'
    if 'anyOf' in schema:
        any_of_types = []
        for item in schema['anyOf']:
            if isinstance(item, dict) and 'type' in item:
                if item['type'] != 'null':
                    any_of_types.append(item['type'])
        if any_of_types:
            schema['type'] = 'array'  # Harmony requires an array type for combined schemas
            schema['items'] = {'type': any_of_types}  # Use 'items' to specify the array items are one of the types
            del schema['anyOf']

    # Recursively process nested 'properties'
    if 'properties' in schema:
        for key, value in schema['properties'].items():
            if isinstance(value, dict):
                trim_schema(value)

    return schema
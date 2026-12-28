from typing import Dict, Any

def _set_all_properties_required(schema: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(schema, dict):
        return schema
    
    if "properties" in schema:
        required = list(schema["properties"].keys())
        schema["required"] = required
        
        # Recursively process all values in the schema dictionary
        for key, value in schema.items():
            if key == "properties":
                continue
            schema[key] = _set_all_properties_required(value)
            
    # Check for lists and recursively process each item in the list
    elif isinstance(schema, list):
        for i in range(len(schema)):
            schema[i] = _set_all_properties_required(schema[i])
            
    else:
        # If it's a dictionary but doesn't have "properties", process its values
        for key, value in schema.items():
            schema[key] = _set_all_properties_required(value)
            
    return schema
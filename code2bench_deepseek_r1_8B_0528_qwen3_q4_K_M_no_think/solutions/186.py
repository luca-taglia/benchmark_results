from typing import List, Dict, Any

def format_tool_descriptions(schemas: List[Dict[str, Any]]) -> str:
    output = []
    for schema in schemas:
        tool_name = schema.get('name', '')
        tool_desc = schema.get('description', '')
        args = schema.get('args', {})
        examples = schema.get('examples', [])
        returns_desc = schema.get('returns', '')
        
        # Format the tool header
        tool_header = f"## {tool_name}\n\n{tool_desc}\n\n"
        output.append(tool_header)
        
        # Format the arguments
        arg_str = "Arguments:\n"
        for arg_name, arg_info in args.items():
            arg_desc = arg_info.get('description', '')
            arg_default = arg_info.get('default', None)
            arg_str += f"- **{arg_name}**: {arg_desc}"
            if arg_default is not None:
                arg_str += f" (default: {arg_default})"
            arg_str += "\n"
        output.append(arg_str)
        
        # Format the examples if provided
        if examples:
            examples_str = "Examples:\n"
            for example in examples:
                examples_str += f"  - {example}\n"
            output.append(examples_str)
        
        # Format the return description if provided
        if returns_desc:
            output.append(f"Returns: {returns_desc}\n")
        
        # Add two newlines between tools
        output.append("\n\n")
    
    # Remove the trailing two newlines from the last tool
    if output:
        output.pop()
    
    return ''.join(output)
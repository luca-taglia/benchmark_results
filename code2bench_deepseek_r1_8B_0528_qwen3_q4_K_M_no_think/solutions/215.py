from typing import Dict, List

def _parse_existing_framework_imports(content: str) -> Dict[str, List[str]]:
    """Parses a string content to extract framework imports categorized by their respective categories.

    This function processes a given string content to identify and extract imports from the 'SuperClaude Framework Components' section. The imports are categorized based on the section headers. The function skips lines that are separators or comments not indicating a category. It ensures that each import is unique within its category.

    Args:
        content (str): The string content to parse, typically the content of a file or a string containing framework components.

    Returns:
        Dict[str, List[str]]: A dictionary where each key is a category name and the corresponding value is a list of unique import files associated with that category. If the framework marker is not found in the content, an empty dictionary is returned.

    Example:
        Given the following content:
        ```
        # ===================================================
        # SuperClaude Framework Components
        # Category1
        @import1
        @import2
        # Category2
        @import3
        ```
        The function will return:
        ```
        {
            'Category1': ['import1', 'import2'],
            'Category2': ['import3']
        }
        """
    lines = content.split('\n')
    framework_start = False
    category = None
    imports = []
    result = {}
    
    for line in lines:
        stripped_line = line.strip()
        if stripped_line == '# SuperClaude Framework Components':
            framework_start = True
            continue
        elif framework_start and stripped_line.startswith('#'):
            # Check if it's a category header
            if stripped_line.startswith('# Category'):
                # Extract the category name (assuming it's the rest of the line after '# Category')
                category_name = stripped_line.replace('# Category', '').strip()
                if category_name:  # Only set category if it's not empty
                    category = category_name
                    imports = []  # Reset the list for the new category
            else:
                # This is a comment that is not a category header, so we skip it
                framework_start = False
        elif framework_start and stripped_line.startswith('@'):
            # It's an import line, process it
            import_name = stripped_line[1:].strip()  # Remove the '@' and any leading/trailing spaces
            if category is not None:
                # Check if we already have this import in the current category
                if import_name not in imports:
                    imports.append(import_name)
            else:
                # This should not happen because we set category only when we see a category header
                pass
        else:
            # If we are in framework_start and the line doesn't start with '@', then it's not an import line
            # But note: the example doesn't have any other content in the framework section, so we just skip
            pass
    
    # After processing, if we are still in framework_start, we need to close it
    if framework_start:
        framework_start = False
    
    return result
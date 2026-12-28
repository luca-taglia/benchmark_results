from typing import Dict, List

def organize_imports_by_category(files_by_category: Dict[str, List[str]]) -> str:
    if not files_by_category:
        return ""
    sorted_files = {category: sorted(files) for category, files in files_by_category.items()}
    output_lines = ["SuperClaude Framework Components"]
    for category, files in sorted_files.items():
        if files:
            output_lines.append(f"\n{category}:")
            for file in files:
                output_lines.append(f"  - @{file}")
    return "\n".join(output_lines)
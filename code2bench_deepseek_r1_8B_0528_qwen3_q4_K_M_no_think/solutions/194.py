from typing import Dict, Any, Optional

def _extract_publication_date(result: Dict[str, Any]) -> Optional[str]:
    # Check for 'pagemap' key and then look for common date keys in its nested dictionaries
    if 'pagemap' in result:
        pagemap = result['pagemap']
        for key in ['date', 'pubdate', 'article:published_time']:
            if key in pagemap:
                return pagemap[key]
            # Also check nested dictionaries in the pagemap value if it exists
            if isinstance(pagemap[key], dict):
                for nested_key in pagemap[key]:
                    if nested_key in ['date', 'pubdate', 'article:published_time']:
                        return pagemap[key][nested_key]
    # Check for 'metatags' key and then look for common date keys in its nested dictionaries
    if 'metatags' in result:
        metatags = result['metatags']
        for key in ['date', 'article:published_time']:
            if key in metatags:
                return metatags[key]
            # Also check nested dictionaries in the metatags value if it exists
            if isinstance(metatags[key], dict):
                for nested_key in metatags[key]:
                    if nested_key in ['date', 'article:published_time']:
                        return metatags[key][nested_key]
    # Check for a direct 'date' key in the result dictionary
    if 'date' in result and isinstance(result['date'], str):
        return result['date']
    # If no date is found, return None
    return None
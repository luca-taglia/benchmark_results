from typing import List

def _get_manual_recommendations(operation: str, failed_components: List[str]) -> List[str]:
    base_recommendations = {
        'network_discovery': [
            'Manually test common ports using telnet or nc',
            'Check for service banners manually',
            'Use online port scanners as alternative'
        ],
        'web_discovery': [
            'Manually browse common directories',
            'Check robots.txt and sitemap.xml',
            'Use browser developer tools for endpoint discovery'
        ],
        'vulnerability_scanning': [
            'Manually test for common vulnerabilities',
            'Check security headers using browser tools',
            'Perform manual input validation testing',
            'Try manual directory browsing',
            'Perform manual vulnerability testing'
        ],
        'subdomain_enumeration': [
            'Use online subdomain discovery tools',
            'Check certificate transparency logs',
            'Perform manual DNS queries'
        ]
    }
    
    # Get base recommendations for the operation
    if operation in base_recommendations:
        base_recs = base_recommendations[operation]
    else:
        # If operation is not recognized, return an empty list or handle appropriately
        base_recs = []
    
    # Get additional recommendations for failed components
    additional_recs = []
    if 'nmap' in failed_components:
        additional_recs.append('Consider using online port scanners')
    if 'gobuster' in failed_components:
        additional_recs.append('Try manual directory browsing')
    if 'nuclei' in failed_components:
        additional_recs.append('Perform manual vulnerability testing')
    
    # Combine base and additional recommendations
    all_recommendations = base_recs + additional_recs
    
    return all_recommendations
from typing import Dict, Any

def generate_summary(report_data: Dict[str, Any]) -> Dict[str, Any]:
    total_tools = len(report_data)
    tools_completed = 0
    critical_issues = 0
    recommendations = []
    
    for tool_name, tool_result in report_data.items():
        if tool_result.get('status') == 'completed':
            tools_completed += 1
            # Check for critical issues in specific tools
            if tool_name == 'atheris' and tool_result.get('crashes_found', 0) > 0:
                critical_issues += 1
                recommendations.append("Critical issue found in atheris: crashes detected. Please investigate the crashes.")
            elif tool_name == 'schemathesis' and tool_result.get('failures', 0) > 0:
                critical_issues += 1
                recommendations.append("Critical issue found in schemathesis: failures detected. Please investigate the failures.")
        else:
            # If the tool did not complete, check for critical issues if available
            if tool_name == 'atheris' and tool_result.get('crashes_found', 0) > 0:
                critical_issues += 1
                recommendations.append(f"{tool_name} did not complete but reported crashes. This may indicate critical issues.")
            elif tool_name == 'schemathesis' and tool_result.get('failures', 0) > 0:
                critical_issues +=
                recommendations.append(f"{tool_name} did not complete but reported failures. This may indicate critical issues.")
    
    # Determine overall status
    if critical_issues > 0:
        overall_status = '❌ CRITICAL ISSUES FOUND'
    elif tools_completed == total_tools:
        overall_status = '✅ PASS'
    else:
        overall_status = '⚠️ PARTIAL'
    
    # If no tools were run, set overall status to '❓ NO RESULTS'
    if total_tools == 0:
        overall_status = '❓ NO RESULTS'
    
    summary = {
        'total_tools': total_tools,
        'tools_completed': tools_completed,
        'critical_issues': critical_issues,
        'recommendations': recommendations,
        'overall_status': overall_status
    }
    
    return summary
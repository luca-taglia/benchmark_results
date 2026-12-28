from typing import Dict, List, Any

def default_get_group_data_meta_info(temp_data: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    total_samples = 0
    num_groups = 0
    total_reward = 0.0
    
    for group, samples in temp_data.items():
        num_groups += 1
        group_size = len(samples)
        total_samples += group_size
        
        for sample in samples:
            if 'reward' in sample:
                total_reward += sample['reward']
    
    avg_group_size = total_samples / num_groups if num_groups > 0 else 0.0
    avg_reward = total_reward / total_samples if total_samples > 0 else 0.0
    
    return {
        'total_samples': total_samples,
        'num_groups': num_groups,
        'avg_group_size': avg_group_size,
        'avg_reward': avg_reward
    }
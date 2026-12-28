from typing import Dict, Optional

def extract_duration_from_data(movie_data: Dict[str, Any]) -> Optional[int]:
    if 'duration_secs' in movie_data:
        return movie_data['duration_secs']
    elif 'duration' in movie_data:
        duration_str = movie_data['duration']
        if duration_str.isdigit():
            return int(duration_str) * 60
        else:
            parts = duration_str.split(':')
            if len(parts) == 3:
                try:
                    hours, minutes, seconds = map(int, parts)
                    return hours * 3600 + minutes * 60 + seconds
                except ValueError:
                    pass
            elif len(parts) == 2:
                try:
                    minutes, seconds = map(int, parts)
                    return minutes * 60 + seconds
                except ValueError:
                    pass
    return None
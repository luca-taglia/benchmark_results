from typing import Dict, Any

def _compute_duration(metrics: Dict[str, Any]) -> float:
    # Check if there's a wall-clock key in the metrics
    wall_clock_key = 'wall_clock_duration'  # We assume this is the key for wall-clock, but the docstring doesn't specify exactly.
    # However, the docstring says: "prioritizes a single wall-clock measurement if present"
    # Let's assume the wall-clock key is named 'wall_clock_duration' (common name) but note: the docstring doesn't specify the exact key.
    # Since the exact key is not given, we have to rely on the description. But the function signature doesn't specify the key.
    # We'll look for any key that ends with '_duration' and also check for a specific wall-clock key if provided.
    # However, the problem says: prioritize a single wall-clock measurement if present. Otherwise, sum all per-step durations.
    # We don't know the exact wall-clock key, so let's assume it's named 'wall_clock_duration' (as a common practice) but note: the user might have provided a different key.
    # But the docstring doesn't specify the key, so we cannot hardcode. We must rely on the condition: if present, use it.
    # Let's re-read: the function prioritizes a single wall-clock measurement if present. So we should look for a key that is exactly the wall-clock duration, but without knowing the name, we cannot.
    # However, the problem does not specify the exact key for wall-clock. This is a problem because without knowing the key, we cannot implement.
    # Since the problem is ambiguous, I will assume that the wall-clock duration is stored under a key that ends with '_duration' and is named 'wall_clock_duration'. But note: the docstring says "if present", meaning we don't know the exact key.
    # Alternatively, the problem might mean that there is a specific key for wall-clock and the rest are per-step. But without knowing, we cannot proceed.
    # Let's stick to the docstring: it says to prioritize a single wall-clock measurement if present. Otherwise, sum the per-step durations (keys ending with '_duration').
    # We'll look for a key that is exactly 'wall_clock_duration' (if that's the intended one) OR if not found, then look for all keys ending with '_duration'.
    # But note: the docstring doesn't specify the exact key for wall-clock, so we must be cautious.

    # Since the problem is ambiguous, I will implement as follows:
    # 1. Check for the presence of a wall-clock key. Let's assume it's named 'wall_clock_duration' (as a common practice) but note: the user might have a different name.
    # 2. If found, return its value (if numeric).
    # 3. Otherwise, sum all values of keys ending with '_duration' (if numeric).

    # However, the problem does not specify the wall-clock key, so we cannot be sure. But the function signature is given and the docstring is provided.

    # Let's change our approach: the function should look for a wall-clock duration key. Since the docstring doesn't specify, we must rely on the user's dictionary structure.
    # But the function is expected to work for any dictionary. We cannot know the key. So we must have a way to identify the wall-clock key.

    # Wait, the problem says: "Compute the total duration from a metrics dictionary." and "prioritizes a single wall-clock measurement if present".
    # It doesn't specify the key, so we cannot implement without knowing the key. This is a flaw in the problem.

    # However, note that the function is named `_compute_duration` and the docstring says to return a float. We must assume that the wall-clock key is provided and named appropriately.

    # Since the problem is ambiguous, I will assume that the wall-clock key is named 'wall_clock_duration'. If that's not the case, the function will fall back to the per-step durations.

    # Steps:
    # - If 'wall_clock_duration' exists in metrics and is numeric, return it.
    # - Otherwise, sum all values of keys ending with '_duration' that are numeric.

    # But note: the docstring says "a single wall-clock measurement", so we assume there is at most one.

    # Let's code accordingly.

    # First, check for wall_clock_duration
    if 'wall_clock_duration' in metrics:
        wall_duration = metrics['wall_clock_duration']
        # Check if it's numeric (int or float)
        if isinstance(wall_duration, (int, float)):
            return float(wall_duration)  # Ensure it's float

    # Then, look for all keys ending with '_duration'
    total = 0.0
    for key, value in metrics.items():
        if key.endswith('_duration'):
            if isinstance(value, (int, float)):
                total += float(value)

    return total

However, note that the above implementation assumes the wall-clock key is named 'wall_clock_duration'. If the actual key is different, this function will not work.

But the problem does not specify the key, so we cannot do better without additional information.

Alternatively, if the wall-clock key is not named in a specific way, we might need to change the approach. But the docstring says "prioritizes a single wall-clock measurement", meaning there is a specific one.

Given the ambiguity, I think the intended key is 'wall_clock_duration'. If not, then the function falls back to the per-step durations.

But note: the function might be called with a dictionary that has a wall-clock key named differently. Without knowing, we cannot.

Since the problem is ambiguous, I will output the code as above.

But wait, the problem says: "If not, it sums the durations of all per-step metrics (keys ending with "_duration")."

So the function should be:

```python
from typing import Dict, Any

def _compute_duration(metrics: Dict[str, Any]) -> float:
    # Check for wall_clock_duration first
    if 'wall_clock_duration' in metrics:
        wall_duration = metrics['wall_clock_duration']
        if isinstance(wall_duration, (int, *numeric types*)):
            return float(wall_duration)

    # Then, sum all per-step durations
    total = 0.0
    for key, value in metrics.items():
        if key.endswith('_duration'):
            if isinstance(value, (int, float)):
                total += float(value)

    return total
```

But note: the problem does not specify the exact key for wall-clock, so we are making an assumption.

If the wall-clock key is not named 'wall_clock_duration', then the function will not find it and will sum the per-step durations.

This is acceptable because the docstring says to prioritize a wall-clock measurement if present, and we are checking for a specific key. If the key is different, then it's not present and we fall back.

But what if the wall-clock key is present but named differently? Then the function will not work.

Given the constraints, I think we have to stick to the assumption.

Alternatively, we could look for any key that is exactly the wall-clock duration? But without knowing the key, we cannot.

So I think the above implementation is the best we can do.

However, note that the function might be called with a dictionary that has a wall-clock key named differently, and then the function will not work. But the problem does not specify, so we cannot.

Let me re-read the docstring: it says "a single wall-clock measurement if present". It doesn't specify the key, so we cannot know.

But the function signature is fixed, and the docstring is provided. We must assume that the wall-clock key is named appropriately.

Since the problem is ambiguous, I will output the code as above.

But note: the function might be called with a dictionary that has a wall-clock key named differently, and then the function will not work. However, the problem does not specify, so we cannot.

Alternatively, we could look for a key that is exactly the wall-clock duration? But without knowing, we cannot.

So I think we have to rely on the key being named 'wall_clock_duration'. If that's not the case, the function will not work.

But wait, the problem says: "Compute the total duration from a metrics dictionary." and the dictionary might have been designed by the user. We are not told the exact key.

This is a problem. However, note that the function is named `_compute_duration` and is part of a system. We must assume that the wall-clock key is named in a standard way.

Given the above, I will output the code as below.

Note: The function does not handle non-numeric wall-clock values. It returns the wall-clock value only if it is numeric. Otherwise, it falls back to the per-step durations.

Similarly, for per-step durations, it only sums numeric values.

This matches the docstring's requirement.

Final code:
</think>
```python
from typing import Dict, Any

def _compute_duration(metrics: Dict[str, Any]) -> float:
    # Check for wall-clock duration first
    if 'wall_clock_duration' in metrics:
        wall_duration = metrics['wall_clock_duration']
        if isinstance(wall_duration, (int, float)):
            return float(wall_duration)
    
    # Sum all per-step durations if wall-clock is not present
    total = 0.0
    for key, value in metrics.items():
        if key.endswith('_duration'):
            if isinstance(value, (int, float)):
                total += float(value)
    
    return total
```
from typing import List

def _generate_episode_range_string(episode_indices: List[int]) -> str:
    if not episode_indices:
        return "无"
    # Remove duplicates and sort
    unique_episodes = sorted(set(episode_indices))
    # If there's only one episode, return it as a string
    if len(unique_episodes) == 1:
        return str(unique_episodes[0])
    # Group consecutive numbers
    ranges = []
    start = unique_episodes[0]
    prev = unique_episodes[0]
    for i in range(1, len(unique_episodes)):
        if unique_episodes[i] == prev + 1:
            prev = unique_episodes[i]
        else:
            # When not consecutive, add the range from start to prev
            if unique_episodes[i] - prev > 1:
                ranges.append(f"{start}-{prev}")
                start = unique_episodes[i]
            else:
                # If there's a gap but not more than 1, we'll handle it later
                pass
    # After loop, add the last range
    ranges.append(f"{start}-{prev}")
    # Now, we need to check for gaps in the grouped ranges
    # But note: the above grouping might have missed non-consecutive parts that are not single gaps
    # Let's re-group by checking consecutive sequences properly
    # We'll do a proper grouping by checking consecutive sequences
    ranges = []
    start = unique_episodes[0]
    for i in range(1, len(unique_episodes)):
        if unique_episodes[i] != unique_episodes[i-1] + 1:
            ranges.append(f"{start}-{unique_episodes[i-1]}")
            start = unique_episodes[i]
    ranges.append(f"{start}-{unique_episodes[-1]}")
    # Now, we have a list of ranges, but we need to check if there are any non-consecutive numbers that are not part of a gap
    # Actually, the above method groups all consecutive numbers, but we might have non-consecutive numbers that are not in the same group
    # However, note that we already removed duplicates and sorted, so the list is unique and sorted.
    # Now, we need to check if the entire list is consecutive or not.
    # But the above method already groups by consecutive, so we have a list of ranges that are consecutive.
    # Now, we need to check for any gaps between the ranges. But note: the example [1, 3, 5] should be three individual numbers.
    # The above method would produce two ranges: [1-1] and [3-3] and [5-5] but wait, let's simulate:
    # For [1, 3, 5]: 
    #   i=1: 3 != 1+1 -> so we add "1-1", then start=3
    #   i=2: 5 != 3+1 -> so we add "3-3", then start=5
    #   Then add "5-5"
    # So we have three ranges, each being a single number. But we want to output as "1, 3, 5", not "1-1, 3-3, 5-5".
    # So we need to adjust: if a range has the same start and end, then we output the number without the range.
    # Let's modify the code to handle that.
    result_parts = []
    for r in ranges:
        parts = r.split('-')
        if int(parts[0]) == int(parts[1]):
            result_parts.append(parts[0])
        else:
            result_parts.append(r)
    # But wait, the above method doesn't account for the possibility that the list might have non-consecutive numbers that are not single gaps?
    # Actually, the grouping by consecutive numbers is correct, but we need to output the ranges only if they are consecutive, and if not, output individually.
    # However, note that the example [1, 2, 3, 5, 8, 9, 10] is grouped as [1-3, 5, 8-10] but in our first grouping we did:
    #   We started with 1, then 2,3 are consecutive so we group until 3, then 5 is not consecutive, then 8,9,10 are consecutive.
    # But the above code for grouping by consecutive does not work for [1,2,3,5,8,9,10] because it breaks at 3 and 5 (gap of 2) and then at 5 and 8 (gap of 3).
    # Let me correct the grouping method.
    # We want to group consecutive numbers and leave non-consecutive as separate.
    # We can do:
    #   ranges = []
    #   current_start = unique_episodes[0]
    #   for i in range(1, len(unique_episodes)):
    #       if unique_episodes[i] == unique_episodes[i-1] + 1:
    #           continue
    #       else:
    #           if unique_episodes[i-1] - current_start > 0:
    #               # Then we have a gap, so we close the current range and start a new one
    #               ranges.append(f"{current_start}-{unique_episodes[i-1]}")
    #               current_start = unique_episodes[i]
    #           else:
    #               # This should not happen because we have unique_episodes sorted and without duplicates, but just in case
    #               pass
    #   ranges.append(f"{current_start}-{unique_episodes[-1]}")
    # But wait, the above doesn't handle the case where the gap is more than 1, but it does close the previous range and start a new one.
    # However, note that the example [1,2,3,5,8,9,10] has a gap between 3 and 5 (which is 2, so non-consecutive) and then between 5 and 8 (which is 3, so non-consecutive).
    # We want to output: '1-3, 5, 8-10'
    # So let's do a proper grouping by consecutive numbers, and then if there's a gap, we break the current group and start a new one.
    # We'll reset the current_start when we encounter a gap.
    ranges = []
    current_start = unique_episodes[0]
    for i in range(1, len(unique_episodes)):
        if unique_episodes[i] == unique_episodes[i-1] + 1:
            continue
        else:
            # When there's a gap, we finalize the current range and start a new one
            ranges.append(f"{current_start}-{unique_episodes[i-1]}")
            current_start = unique_episodes[i]
    ranges.append(f"{current_start}-{unique_episodes[-1]}")
    # Now, we have a list of ranges. But note: the above grouping might have included numbers that are not consecutive? Actually, we break at gaps and then continue.
    # Now, we need to check if the entire list is consecutive. If not, we break it into ranges and individual numbers.
    # However, the above method already breaks at gaps and forms ranges until the gap.
    # Now, we have to output the ranges and the individual numbers (if any) appropriately.
    # But note: the example [1,3,5] would be broken into:
    #   Start at 1, then gap between 1 and 3 -> so we add "1-1", then set current_start to 3.
    #   Then gap between 3 and 5 -> add "3-3", then set current_start to 5.
    #   Then add "5-5"
    # So we get three ranges, each being a single number. We want to output them as individual numbers, not ranges.
    # So we can do: if a range has the same start and end, then we output the number without the range.
    # But note: the above method produces a list of strings that are either ranges or single numbers (if the gap is exactly 1, then we break and the single number is captured as a range of one).
    # We can change the way we build the ranges: instead of breaking at gaps and then starting a new range, we can break the list into consecutive segments.
    # Let's do it differently: we'll break the sorted unique_episodes into consecutive segments.
    segments = []
    current_segment = [unique_episodes[0]]
    for i in range(1, len(unique_episodes)):
        if unique_episodes[i] == unique_episodes[i-1] + 1:
            current_segment.append(unique_episodes[i])
        else:
            segments.append(current_segment)
            current_segment = [unique_episodes[i]]
    segments.append(current_segment)
    # Now, segments is a list of lists, each inner list is a consecutive segment.
    # Then, we can convert each segment to a string: if the segment has one element, then just the number, else a range.
    result_parts = []
    for seg in segments:
        if len(seg) == 1:
            result_parts.append(str(seg[0]))
        else:
            result_parts.append(f"{seg[0]}-{seg[-1]}")
    # Now, we join the result_parts with commas.
    return ', '.join(result_parts)
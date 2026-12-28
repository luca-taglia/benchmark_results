from typing import List

def format_index_ranges(indices: List[int]) -> str:
    if not indices:
        return ""
    indices.sort()
    ranges = []
    start = indices[0]
    prev = indices[0]
    for i in range(1, len(indices)):
        if indices[i] != prev + 1:
            ranges.append(f"{start}-{prev}")
            start = indices[i]
            prev = indices[i]
        else:
            prev = indices[i]
    ranges.append(f"{start}-{prev}")
    result = []
    for r in ranges:
        parts = r.split('-')
        if int(parts[1]) - int(parts[0]) == 1:
            # If the range has only two consecutive numbers, we might want to list them individually?
            # But note: the example [0,1,2,3] becomes '0-3', so we don't break consecutive ranges.
            # However, the problem says: consecutive indices are represented as ranges, non-consecutive individually.
            # So we break at non consecutive, and then we have to check if the range has more than one element?
            # Actually, the example [0,2,3,5] becomes '0,2-3,5'. So we break the consecutive part and then represent it as a range.
            # But note: the consecutive part might be more than two numbers, so we don't break it until we see a gap.
            # We are already breaking at gaps, so we just need to output the range as is.
            # However, the example [1,3,5,7] has no consecutive, so we output each individually.
            # But what if we have a range of two? We output as range, but the problem doesn't specify if two consecutive should be broken or not.
            # Let's stick to the algorithm: we break the list into consecutive groups and then output each group as a range if it has more than one element, else as individual.
            # But note: the example [0,2,3,5] breaks into [0] and [2,3] and [5]. Then [2,3] is a range of two, so we output '2-3'. Similarly, [0,1,2,3] is one group of four, so '0-3'.
            # We are already doing that, but in the above code we are outputting every group as a range, even if the group has only one element? 
            # Actually, no: in the above code, we break the list and then for each group we output a range. But if the group has only one element, then the range would be the same number to itself, which is not desired.
            # We need to change: we should output a group as a range only if it has at least two elements, otherwise as a single number.
            # Let's adjust the code accordingly.
            pass

    # Let's rewrite the function to handle this properly.
    if not indices:
        return ""
    indices.sort()
    ranges = []
    start = indices[0]
    prev = indices[0]
    for i in range(1, len(indices)):
        if indices[i] != prev + 1:
            # Close the current range and start a new one
            if prev != start:
                ranges.append(f"{start}-{prev}")
            else:
                ranges.append(str(start))
            start = indices[i]
            prev = indices[i]
        else:
            prev = indices[i]
    # After the loop, close the last range
    if prev != start:
        ranges.append(f"{start}-{prev}")
    else:
        ranges.append(str(start))

    # Now, we have a list of strings for each group. We need to combine them with commas.
    return ','.join(ranges)

# But wait, the above code doesn't work for the example [0,2,3,5] because it breaks the consecutive part and then the last part is [5] which is not consecutive to the previous group.
# Let me test with [0,2,3,5]:
#   indices = [0,2,3,5]
#   start=0, prev=0
#   i=1: 2 != 0+1 -> close current range: since 0==0, we append '0' (as string) and then start=2, prev=2.
#   i=2: 3 == 2+1 -> so we set prev=3, then close the loop and then we have a range from 2 to 3? But then we break at 5.
#   Then we have two groups: [0] and [2,3] and [5]. Then we output: '0,2-3,5'

# However, the above code does not handle the case when the group has only one element. We are appending the string of the start (which is the same as prev) for single element groups.

# But note: the example [1,3,5,7] should output each individually. So the code above would output: '1,3,5,7'

# Let's fix the code to handle the single element groups properly.

# We can do:
#   We break the list into consecutive groups.
#   Then, for each group, if the group has more than one element, we output as a range, else as a single number.

# Revised plan:
#   Sort the indices.
#   Traverse and break into groups where each group is consecutive.
#   Then, for each group, if the group has length 1, output the number, else output the range.

# Let's write the code accordingly.

def format_index_ranges(indices: List[int]) -> str:
    if not indices:
        return ""
    indices.sort()
    ranges = []
    start = indices[0]
    prev = indices[0]
    for i in range(1, len(indices)):
        if indices[i] != prev + 1:
            # End the current group
            if prev == start:
                ranges.append(str(start))
            else:
                ranges.append(f"{start}-{prev}")
            start = indices[i]
            prev = indices[i]
        else:
            prev = indices[i]
    # End the last group
    if prev == start:
        ranges.append(str(start))
    else:
        ranges.append(f"{start}-{prev}")
    return ','.join(ranges)

# Let's test with the examples:
# Example 1: [0,1,2,3]
#   start=0, prev=0
#   i=1: 1==0+1 -> prev=1
#   i=2: 2==1+1 -> prev=2
#   i=3: 3==2+1 -> prev=3
#   Then we end the group: since 3==0, we append '0-3'
#   Returns '0-3'

# Example 2: [0,2,3,5]
#   start=0, prev=0
#   i=1: 2 != 0+1 -> append '0' (since prev==start) and then start=2, prev=2.
#   i=2: 3==2+1 -> prev=3.
#   i=3: 5 != 3+1 -> append '2-3' and then start=5, prev=5.
#   Then end: append '5'
#   So we have ['0', '2-3', '5'] -> '0,2-3,5'

# Example 3: [1,3,5,7]
#   start=1, prev=1
#   i=1: 3 != 1+1 -> append '1', then start=3, prev=3.
#   i=2: 5 != 3+1 -> append '3', then start=5, prev=5.
#   i=3: 7 != 5+1 -> append '5', then start=7, prev=7.
#   Then append '7'
#   So we have ['1','3','5','7'] -> '1,3,5,7'

# Example 4: [10,11,12,14,15]
#   start=10, prev=10
#   i=1: 11==10+1 -> prev=11
#   i=2: 12==11+1 -> prev=12
#   i=3: 14 != 12+1 -> append '10-12', then start=14, prev=14.
#   i=4: 15==14+1 -> prev=15
#   Then append '14-15'
#   So we have ['10-12','14-15'] -> '10-12,14-15'

# This matches the examples.

# However, note that the example [0,2,3,5] is broken into three groups: [0], [2,3], [5]. The code above does that.

# But wait, what if we have a list with duplicates? The problem says the list should be sorted, but doesn't say about duplicates.
# Let's assume duplicates are allowed? The examples don't have duplicates.

# If duplicates are allowed, then we should handle them. The problem says "a list of integers representing indices", and indices are usually unique, but let's consider.

# Example: [0,0,1,2,3]
#   After sorting: [0,0,1,2,3]
#   We start with 0, then next 0: 0 != 0+1 -> so we break the group at the first 0? Then we have two groups: [0] and [0,1,2,3]?
#   But that would be incorrect because the first two zeros are consecutive? Actually, consecutive in the sense of increasing by 1.

# We should treat duplicates as consecutive? Because 0 to 0 is consecutive (difference 0, but we are checking for +1). So 0 and 0: 0 != 0+1? No, 0==0+0, so we don't break.

# Let's adjust the condition: we break when the current index is not equal to the previous index + 1.

# In the example [0,0,1,2,3]:
#   start=0, prev=0
#   i=1: 0 != 0+1 -> true, so we break: append '0' (since prev==start) and then start=0, prev=0? Wait, no: we set start=0 and prev=0 again? That would be wrong.

# We need to handle duplicates properly. The problem doesn't specify, but let's assume that duplicates are not allowed because indices are usually unique.

# However, to be safe, we can consider that if there is a duplicate, then we break the consecutive sequence because the next index should be at least the previous one + 1.

# But note: the condition is `indices[i] != prev + 1`. If we have [0,0,1,2,3], then at i=1: 0 != 0+1 -> true, so we break and then set start=0 and prev=0 again? That would be the same as the first group.

# We should avoid duplicates by making sure we don't have them? Or handle them by skipping duplicates?

# Let's read the problem: it says "a list of integers representing indices". It doesn't say they are unique.

# We should handle duplicates by treating them as part of the same index? Or break the consecutive sequence?

# Example: [0,0,1,2,3] should be formatted as:
#   The first two zeros are consecutive? But they are the same. So we break the consecutive sequence because we are expecting an increase of 1.

# So the condition is: if the current index is not the previous index + 1, then break.

# In the example [0,0,1,2,3]:
#   We break at the second 0 because 0 != 0+1 (which is 1). Then we have two groups: [0] and [0,1,2,3]. But that doesn't look right.

# Alternatively, we can remove duplicates first? But the problem doesn't say.

# Let's stick to the requirement: the list should be sorted in ascending order. And we are to format consecutive indices as ranges.

# Consecutive in the sense of being adjacent in the integer line. So if we have two zeros, they are not consecutive (unless we consider 0 to 0 as consecutive, but then the next number should be 1). 

# The problem says: consecutive indices. In the context of indices, they are usually unique, but if duplicates are present, then they are not consecutive because consecutive means increasing by 1.

# So we can assume that duplicates break the consecutive sequence.

# But note: the example [0,0,1,2,3] is not provided. Let's assume the input list has unique indices? The problem says "a list of integers representing indices", and in programming, indices are often unique.

# However, to be robust, we can remove duplicates first.

# Let's change the code to remove duplicates.

# Steps:
#   Sort the list and remove duplicates.

# Example: [0,0,1,2,3] becomes [0,1,2,3] -> then we break into one group [0,1,2,3] -> '0-3'

# But if we remove duplicates, then the example [0,2,3,5] remains the same.

# The problem doesn't specify about duplicates, so let's remove them to be safe.

# Revised code:

def format_index_ranges(indices: List[int]) -> str:
    if not indices:
        return ""
    # Remove duplicates and sort
    unique_indices = sorted(set(indices))
    ranges = []
    start = unique_indices[0]
    prev = unique_indices[0]
    for i in range(1, len(unique_indices)):
        if unique_indices[i] != prev + 1:
            if prev == start:
                ranges.append(str(start))
            else:
                ranges.append(f"{start}-{prev}")
            start = unique_indices[i]
            prev = unique_indices[i]
        else:
            prev = unique_indices[i]
    if prev == start:
        ranges.append(str(start))
    else:
        ranges.append(f"{start}-{prev}")
    return ','.join(ranges)

# Now, test with [0,0,1,2,3]:
#   unique_indices = [0,1,2,3]
#   Then we break into one group: '0-3'

# But what if the duplicates are in the middle? Example: [0,1,1,2,3]
#   unique_indices = [0,1,2,3] -> same result.

# This is acceptable because duplicates are not consecutive in the integer sense.

# However, note that the problem says the list should be sorted. We are removing duplicates and then sorting, which is okay.

# But the problem doesn't say to remove duplicates. It says "a list of integers representing indices", and if the same index appears twice, then it's not a typical index set.

# Let's assume the input list may have duplicates and we should remove them.

# But the problem says: "The list should be sorted in ascending order for correct range detection." It doesn't say anything about duplicates.

# We'll go with the above code that removes duplicates.

# However, the problem examples do not have duplicates, so we must be cautious.

# Alternatively, we can leave duplicates and just break the consecutive sequence when the next number is not the previous + 1, but then we might have multiple groups for the same number.

# Example: [0,0,1,2,3] without removing duplicates:
#   unique_indices = [0,0,1,2,3] (but set removes duplicates, so we are safe)

# Since we are using set, duplicates are removed.

# But note: the problem says "a list of integers representing indices", and if the same index is repeated, then it's not a typical index set. So removing duplicates is acceptable.

# Let's output the code accordingly.

# However, the problem does not specify to remove duplicates, but it doesn't say they are unique either. We'll assume duplicates are not intended and remove them.

# Final code:

from typing import List

def format_index_ranges(indices: List[int]) -> str:
    if not indices:
        return ""
    unique_indices = sorted(set(indices))
    ranges = []
    start = unique_indices[0]
    prev = unique_indices[0]
    for i in range(1, len(unique_indices)):
        if unique_indices[i] != prev + 1:
            if prev == start:
                ranges.append(str(start))
            else:
                ranges.append(f"{start}-{prev}")
            start = unique_indices[i]
            prev = unique_indices[i]
        else:
            prev = unique_indices[i]
    if prev == start:
        ranges.append(str(start))
    else:
        ranges.append(f"{start}-{prev}")
    return ','.join(ranges)

# But wait, the above code does not handle the case when the list has only one element. Let's test with [5]:
#   unique_indices = [5]
#   start=5, prev=5
#   loop doesn't run
#   then we check: prev==start -> True, so we append '5'
#   returns '5'

# That's correct.

# However, note that the condition in the loop is `if unique_indices[i] != prev + 1`. We are using the set, so duplicates are removed.

# We'll output the code as above.

# But note: the problem says the list should be sorted. We are sorting the set, which is correct.

# Let me write the code again without the set if the problem doesn't require removing duplicates, but the examples don't have duplicates and the problem doesn't specify.

# Since the problem says "a list of integers representing indices", and in many contexts indices are unique, but to be safe we remove duplicates.

# However, the problem does not explicitly say to remove duplicates, so we might be overstepping.

# Let's re-read: the function takes a list of integers. The examples are without duplicates.

# We can do two things: either remove duplicates or not. But the problem says "format into a compact range string representation", and if duplicates are present, then they are not compact because we would have to list the same index twice.

# So it's reasonable to remove duplicates.

# We'll keep the code as above.

# But note: the problem says the list should be sorted. We are sorting the set, which is ascending order.

# We are good.

# However, the code above has a bug: when we break the group, we set start and prev to the new element, but then we don't update the start until the next break. That is correct.

# Let's test with [0,2,3,5]
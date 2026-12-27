# Subarray Sum Equals K (LeetCode 560)
# Count the subarrays whose sum is exactly k.
# nums = [1, 2, 3], k = 3 -> 2 ([1, 2] and [3])
# A subarray is continuous: the elements must be next to each other.

nums = [1, 2, 3]
k = 3

from collections import defaultdict
from typing import List

# Approach: Prefix sum + hash map
# prefix_sum = sum of everything from the start up to the current number.
#
# Visual: a subarray sum is one prefix sum minus an older one
#   nums         1    2    3
#   prefix  0    1    3    6
#                     |    |
#                     |----|  6 - 3 = 3, so the subarray [3] has sum 3
#
#   |---- older prefix ----|---- subarray = k ----|
#   |---------------- prefix_sum -----------------|
#
#   prefix_sum - older = k   ->   older = prefix_sum - k
# So at every number ask: how many times have I already seen prefix_sum - k?
# Each time is the start of one more subarray with sum k.
#
# Why not a sliding window? The numbers can be negative, so a bigger window
# does not always mean a bigger sum, and we cannot tell when to shrink.
# Time: O(n), Space: O(n)
def getK(nums , k ):
    seen = defaultdict(int)  # prefix sum -> how many times it was seen

    # The empty prefix (sum 0, before any number) counts once.
    # Without it we miss subarrays that start at index 0, such as [1, 2].
    seen[0] = 1
    count = 0
    prefix_sum = 0

    for num in nums:
        prefix_sum +=num

        # Add the number of times, not just 1: the same prefix sum can appear
        # more than once when there are zeros or negative numbers.
        # .get() looks up without adding a new key to the map.
        count  += seen.get(prefix_sum - k , 0 )

        # Save after checking. If we saved first, then with k = 0 the current
        # prefix would match itself, which is an empty subarray.
        seen[prefix_sum] +=1

    return count


# Dry run for [1, 2, 3], k = 3
# Start: seen = {0:1}, count = 0
# num  prefix_sum  prefix_sum - k  times seen  count  seen after
#  1       1            -2             0         0    {0:1, 1:1}
#  2       3             0             1         1    {0:1, 1:1, 3:1}
#  3       6             3             1         2    {0:1, 1:1, 3:1, 6:1}


# Debug helper: same logic as getK, but prints every step.
def debugGetK(nums, k):
    seen = defaultdict(int)
    seen[0] = 1
    count = 0
    prefix_sum = 0
    print(f"nums = {nums}, k = {k}, seen = {dict(seen)}")

    for i, num in enumerate(nums):
        prefix_sum += num
        need = prefix_sum - k
        found = seen.get(need, 0)
        count += found
        print(f"i={i}  num={num}  prefix_sum={prefix_sum}  need={need}"
              f"  found={found}  count={count}")

        # Show the subarrays ending at i that have sum k.
        for start in range(i + 1):
            if sum(nums[start:i + 1]) == k:
                print(f"    match: nums[{start}..{i}] = {nums[start:i + 1]}")

        seen[prefix_sum] += 1
        print(f"    seen={dict(seen)}")

    print(f"Answer: {count}")
    return count


# Quick revision
# 1. Subarray sum = current prefix - older prefix.
# 2. Look for prefix_sum - k in the map.
# 3. Start with seen[0] = 1.
# 4. Order: add to the prefix, check, then save.
# 5. The map stores counts, because we count subarrays. For the longest
#    subarray with sum k, store the first index of each prefix instead.

print(getK(nums , k))  # 2

# Uncomment to see every step:
# debugGetK(nums, k)
# debugGetK([1, -1, 1], 1)  # 3: prefix 0 is seen twice, so counts matter

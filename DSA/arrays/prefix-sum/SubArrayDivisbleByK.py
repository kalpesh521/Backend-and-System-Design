# Subarray Sums Divisible by K (LeetCode 974)
# Count the subarrays whose sum is a multiple of k. 0 is a multiple too.
# nums = [4, 5, 0, -2, -3, 1], k = 5 -> 7

nums = [4, 5, 0, -2, -3, 1]
k = 5

# Approach 1: Brute force
# Try every start, and grow the subarray to the right one number at a time.
#
# Visual: nums = [4, 5, 0], k = 5
#   start=0   [4] 5  0     sum 4   no
#             [4  5] 0     sum 9   no
#             [4  5  0]    sum 9   no
#   start=1    4 [5] 0     sum 5   yes
#              4 [5  0]    sum 5   yes
#   start=2    4  5 [0]    sum 0   yes      count 3
# Time: O(n^2), Space: O(1)
def SubArrayDivisibleKBrute(nums, k):
    count = 0
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            if total % k == 0:
                count += 1
    return count


# From brute force to optimal: instead of trying every start, ask the map
# "how many older prefixes have the same remainder as me?"

# Approach 2 (optimal): Prefix sum remainder + hash map of counts
#
# Visual: same remainder twice -> the part in between is a multiple of k
#   nums              4    5    0
#   prefix       0    4    9    9
#   remainder    0    4    4    4
#                     |----|         [5]
#                     |---------|    [5, 0]
#                          |----|    [0]
# Time: O(n), Space: O(min(n, k)), as there are only k possible remainders
def SubArrayDivisibleK(nums , k):
    # remainder -> how many times it was seen.
    # The empty prefix has remainder 0, so subarrays from index 0 count.
    remainder_map = {0 : 1}
    prefix_sum = 0
    count = 0

    for num in nums:
        prefix_sum += num
        remainder =prefix_sum % k

        # Python never gives a negative remainder when k > 0, so this never
        # runs here. Java, C++ and JavaScript need it.
        if remainder < 0 :
            remainder +=k

        # Each older prefix with this remainder is one more subarray.
        if remainder in remainder_map:
            count += remainder_map[remainder]

        # Save after checking, so a prefix does not match itself.
        remainder_map[remainder] = remainder_map.get(remainder , 0)+1

    return  count


# Dry run for [4, 5, 0, -2, -3, 1], k = 5
# Start: remainder_map = {0:1}
#  num  prefix_sum  remainder  times seen  count  map after
#   4       4           4          0         0    {0:1, 4:1}
#   5       9           4          1         1    {0:1, 4:2}
#   0       9           4          2         3    {0:1, 4:3}
#  -2       7           2          0         3    {0:1, 4:3, 2:1}
#  -3       4           4          3         6    {0:1, 4:4, 2:1}
#   1       5           0          1         7    {0:2, 4:4, 2:1}


# Quick revision
# 1. Same remainder twice -> the part in between is a multiple of k.
# 2. Start with {0: 1}. Order: add, check, then save.
# 3. Which value goes in the map?
#    Count subarrays (this one, 560) -> how many times it was seen
#    Check the length (523)          -> first index where it was seen
# 4. Clue: "count subarrays" + "divisible by k" -> remainder map.

print(SubArrayDivisibleKBrute(nums, k))  # 7
print(SubArrayDivisibleK(nums , k ))     # 7

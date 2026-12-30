# Maximum Subarray (LeetCode 53)
# Find the biggest sum of numbers that sit next to each other.
# At least one number must be picked.
# [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6 ([4, -1, 2, 1])

nums = [-2,1,-3,4,-1,2,1,-5,4]

# Approach 1: Brute force
# Try every start, and grow the group to the right one number at a time.
#
# Visual: nums = [4, -1, 2]
#   start=0   [4] -1  2     sum 4
#             [4  -1] 2     sum 3
#             [4  -1  2]    sum 5   best
#   start=1    4 [-1] 2     sum -1
#              4 [-1  2]    sum 1
#   start=2    4  -1 [2]    sum 2
# Time: O(n^2), Space: O(1)
def MaxSubarrayBrute(nums):
    best = nums[0]
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, total)
    return best


# From brute force to optimal: we do not need to try every start.
# A group with a negative sum only pulls down the next number, so drop it.

# Approach 2 (optimal): Kadane's algorithm
#
# Visual: drop the group when its sum goes below 0
#   [-2]  [1  -3]  [4  -1  2  1  -5  4]
#   drop   drop     |---------|
#                   sum 6, best
# Time: O(n), Space: O(1)
def MaxSubarray(nums):
    maxSum = nums[0]   # not 0: the answer can be negative
    curSum = 0

    for num in nums:
        curSum += num
        maxSum = max(maxSum, curSum)   # save first
        if curSum < 0:                 # then drop a negative group
            curSum = 0
    return maxSum


# Dry run for [-2, 1, -3, 4, -1, 2, 1, -5, 4]
#  num  curSum  maxSum  drop?
#  -2     -2      -2    yes
#   1      1       1    no
#  -3     -2       1    yes
#   4      4       4    no
#  -1      3       4    no
#   2      5       5    no
#   1      6       6    no
#  -5      1       6    no
#   4      5       6    no      answer 6


# Common mistake: dropping the group before saving maxSum
#   if curSum < 0: curSum = 0; continue      <- skips the max() line
# With all negatives, maxSum never updates: [-3, -1] gives -3, not -1.


# Quick revision
# 1. Add the number, save the best, drop the group if it is below 0.
# 2. Start maxSum at nums[0], for arrays with only negatives.
# 3. Same idea in one line: curSum = max(num, curSum + num)
#    "start new, or join the group before me?"
# 4. Clue: "maximum or minimum subarray sum" -> Kadane's.

print(MaxSubarrayBrute(nums))  # 6
print(MaxSubarray(nums))       # 6

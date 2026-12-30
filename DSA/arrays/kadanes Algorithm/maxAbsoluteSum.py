# Maximum Absolute Sum of Any Subarray (LeetCode 1749)
# Find the group of neighbours whose sum is farthest from 0.
# The minus sign is ignored: -8 counts as 8. An empty group (sum 0) is allowed.
# [1, -3, 2, 3, -4] -> 5 ([2, 3])

nums = [1,-3,2,3,-4]

# Approach 1: Brute force
# Try every start and end, and keep the biggest abs(sum).
#
# Visual: nums = [2, -5, 1]
#   start=0   [2] -5  1     sum 2    abs 2
#             [2  -5] 1     sum -3   abs 3
#             [2  -5  1]    sum -2   abs 2
#   start=1    2 [-5] 1     sum -5   abs 5   best
#              2 [-5  1]    sum -4   abs 4
#   start=2    2  -5 [1]    sum 1    abs 1
# Time: O(n^2), Space: O(1)
def maxAbsoluteSumBrute(nums):
    best = 0
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, abs(total))
    return best


# From brute force to optimal: the sum farthest from 0 is either the biggest
# sum or the smallest sum. Kadane's finds both in one loop.

# Approach 2 (optimal): Kadane's twice (max and min)
#
# Visual: for [1, -3, 2, 3, -4]
#   -4 ------------ 0 --------------- 5
#   smallest                    biggest
#   distance 4                  distance 5  -> answer 5
# Time: O(n), Space: O(1)
def maxAbsoluteSum(nums):

    curMax = curMin = 0
    bestMax = bestMin =  0   # 0 is fine: an empty group is allowed

    for num in nums:
        # Start new, or join the group before me? Pick the bigger.
        curMax  =max(num ,  num + curMax )
        bestMax = max(bestMax , curMax)

        # Same question, but pick the smaller.
        curMin = min(num , num + curMin)
        bestMin = min(bestMin , curMin)

    # bestMin is 0 or less, so the minus gives its distance from 0.
    return max(bestMax , - bestMin)


# Dry run for [1, -3, 2, 3, -4]
#  num  curMax  bestMax  curMin  bestMin
#   1      1       1        1       0
#  -3     -2       1       -3      -3
#   2      2       2       -1      -3
#   3      5       5        2      -3
#  -4      1       5       -4      -4
# Answer: max(5, 4) = 5


# Quick revision
# 1. Farthest from 0 = biggest sum or smallest sum.
# 2. Run Kadane's for max and min in the same loop.
# 3. Answer = max(bestMax, -bestMin).
# 4. Clue: "absolute sum of a subarray" -> Kadane's twice.

print(maxAbsoluteSumBrute(nums))  # 5
print(maxAbsoluteSum(nums))       # 5

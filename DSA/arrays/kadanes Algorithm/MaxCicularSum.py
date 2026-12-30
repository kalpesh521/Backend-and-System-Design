# Maximum Sum Circular Subarray (LeetCode 918)
# Find the biggest sum of neighbours when the array is a circle: the last
# number is next to the first. At least one number must be picked.
# [1, -2, 3, -2] -> 3 ([3])
# [5, -3, 5] -> 10 (the last 5 joins the first 5)

nums = [1,-2,3,-2]

# Approach 1: Brute force
# From every start, take up to n numbers. % n goes back to the front.
#
# Visual: nums = [5, -3, 5], start=2
#    5  -3 [5]    sum 5
#    5] -3 [5     sum 10   best, wrapped around
# Time: O(n^2), Space: O(1)
def MaxCircularSumBrute(nums):
    n = len(nums)
    best = nums[0]
    for start in range(n):
        total = 0
        for length in range(n):   # at most n, so no number is used twice
            total += nums[(start + length) % n]
            best = max(best, total)
    return best


# From brute force to optimal: there are only two kinds of groups.

# Approach 2 (optimal): Kadane's twice (max and min) + total
#
# Case 1: no wrap, normal Kadane's
#   1  -2 [3] -2          best 3
#
# Case 2: wrap. The part we skip is one piece in the middle.
#   [5]  -3  [5]
#   take skip take        total - skipped = 7 - (-3) = 10
#   To get the most, skip the smallest piece: total - bestMin
# Time: O(n), Space: O(1)
def MaxCircularSum(nums):
    total = 0
    curMax = curMin = 0
    bestMax = bestMin = nums[0]

    for num in nums:
        # Best piece: start new, or join the group before me?
        curMax  =max(num ,  num + curMax )
        bestMax = max(bestMax , curMax)

        # Worst piece: same question, but pick the smaller.
        curMin = min(num , num + curMin)
        bestMin = min(bestMin , curMin)

        total += num

    # All negative: the worst piece is the whole array, so total - bestMin
    # is 0, an empty group. That is not allowed. Check after the loop.
    if bestMax < 0:
        return bestMax

    return max(bestMax , total - bestMin)


# Dry run for [5, -3, 5]
#  num  curMax  bestMax  curMin  bestMin  total
#   5      5       5        5       5       5
#  -3      2       5       -3      -3       2
#   5      7       7        2      -3       7
# Answer: max(7, 7 - (-3)) = 10


# Common mistake: putting the bestMax < 0 check inside the loop
# It returns before seeing the rest: [-1, 5] gives -1, not 5.


# Quick revision
# 1. No wrap = bestMax. Wrap = total - bestMin.
# 2. Answer = the bigger of the two.
# 3. All negative: return bestMax. Check after the loop.
# 4. Clue: "circular" + "subarray sum" -> remove the worst piece.

print(MaxCircularSumBrute(nums))  # 3
print(MaxCircularSum(nums))       # 3

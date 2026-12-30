# Maximum Product Subarray (LeetCode 152)
# Find the biggest product of numbers that sit next to each other.
# [2, 3, -2, 4] -> 6 ([2, 3])

nums =[2,3,-2,4]

# Approach 1: Brute force
# Try every start, and grow the group to the right one number at a time.
#
# Visual: nums = [2, 3, -2]
#   start=0   [2] 3  -2     product 2
#             [2  3] -2     product 6   best
#             [2  3  -2]    product -12
#   start=1    2 [3] -2     product 3
#              2 [3  -2]    product -6
#   start=2    2  3 [-2]    product -2
# Time: O(n^2), Space: O(1)
def MaxProductBrute(nums):
    best = nums[0]
    for start in range(len(nums)):
        product = 1
        for end in range(start, len(nums)):
            product *= nums[end]
            best = max(best, product)
    return best


# From brute force to optimal: look at how many negatives there are.
#   Even: the minus signs cancel, so take everything.
#   Odd:  one negative must be left out. Cutting there leaves a group that
#         touches the left end or the right end.
# So it is enough to multiply from the left and from the right.

# Approach 2 (optimal): Prefix product + suffix product
#
# Visual: one negative, so the best group is on one side of it
#    2   3   -2   4
#   |-----|      |--|
#   prefix 6     suffix 4      answer 6
#
# A zero makes every product 0, so it splits the array into parts.
# After a zero, start again from 1.
# Time: O(n), Space: O(1)
def MaxProduct(nums):
    prefix = 1   # product from the left
    suffix = 1   # product from the right
    ans = float('-inf')
    n = len(nums)

    for i in range(n):
        # The last number was 0: start a new part.
        if prefix == 0 :
            prefix = 1
        if suffix  == 0 :
            suffix  = 1
        prefix*=nums[i]
        suffix*=nums[n-1-i]   # same step, but from the end
        ans = max(ans , prefix , suffix)
    return ans


# Dry run for [2, 3, -2, 4]
#  i  from left  prefix  from right  suffix  ans
#  0      2         2         4         4     4
#  1      3         6        -2        -8     6
#  2     -2       -12         3       -24     6
#  3      4       -48         2       -48     6


# Quick revision
# 1. Multiply from the left and from the right, keep the biggest.
# 2. After a zero, start again from 1.
# 3. Why normal Kadane's fails: a negative product is not useless. Another
#    negative can make it big: [-2, 3, -4] -> 24.
# 4. Clue: "maximum product subarray" -> prefix and suffix product.

print(MaxProductBrute(nums))  # 6
print(MaxProduct(nums))       # 6

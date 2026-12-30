# Find Pivot Index (LeetCode 724)
# Find the index where the sum of everything on the left equals the sum of
# everything on the right. The number at the pivot is in neither sum.
# Return the leftmost pivot, or -1 if there is none.
# [1, 7, 3, 6, 5, 6] -> 3

arr=[1,7,3,6,5,6]

# Approach 1: Brute force
# For each index, add up the left side and the right side again.
#
# Visual: _ is the index being checked
#   i=0   _  7  3  6  5  6     left 0    right 27   no
#   i=1   1  _  3  6  5  6     left 1    right 20   no
#   i=2   1  7  _  6  5  6     left 8    right 17   no
#   i=3   1  7  3  _  5  6     left 11   right 11   yes, return 3
# Time: O(n^2), Space: O(1)
def getPivotBrute(arr):
    for i in range(len(arr)):
        left_sum = 0
        for j in range(i):
            left_sum += arr[j]

        right_sum = 0
        for j in range(i + 1, len(arr)):
            right_sum += arr[j]

        if left_sum == right_sum:
            return i
    return -1


# From brute force to optimal: keep the left sum as we move, and get the
# right sum from the total.

# Approach 2 (optimal): Running left sum + total sum
#
# Visual: at the pivot, both sides balance
#   1  7  3  [6]  5  6
#   |-----|       |--|
#   left 11       right 11
#
# The three parts always add up to the total:
#   left_sum + arr[i] + right_sum = total_sum
#   right_sum = total_sum - left_sum - arr[i]
# So there is no need to add up the right side again for every index,
# which would make it O(n^2).
# Time: O(n), Space: O(1)
def getPivot(arr):
    total_sum = sum(arr)

    left_sum = 0  # nothing is on the left of index 0

    for i in range(len(arr)):
        right_sum = total_sum - left_sum - arr[i]

        # The first match is the leftmost pivot, so return at once.
        if (left_sum == right_sum):
            return i

        # Add arr[i] only after checking: it is on the left of the next
        # index, but not on the left of itself.
        left_sum+= arr[i]
    return -1


# Dry run for [1, 7, 3, 6, 5, 6], total_sum = 28
#  i  arr[i]  left_sum  right_sum  equal?
#  0    1        0         27      no
#  1    7        1         20      no
#  2    3        8         17      no
#  3    6       11         11      yes, return 3


# Quick revision
# 1. right_sum = total_sum - left_sum - arr[i]
# 2. Order: find right_sum, compare, then add arr[i] to left_sum.
# 3. The pivot can be at either end, where the empty side has sum 0:
#    [2, 1, -1] -> 0, as the right side is 1 + (-1) = 0

print(getPivotBrute(arr))  # 3
print(getPivot(arr))       # 3

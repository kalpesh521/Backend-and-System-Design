# Find Pivot Index (LeetCode 724)
# Find the index where the sum of everything on the left equals the sum of
# everything on the right. The number at the pivot is in neither sum.
# Return the leftmost pivot, or -1 if there is none.
# [1, 7, 3, 6, 5, 6] -> 3

arr=[1,7,3,6,5,6]

# Approach: Running left sum + total sum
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


# Debug helper: same logic as getPivot, but prints every step.
# [ ] marks the index being checked.
def debugGetPivot(arr):
    total_sum = sum(arr)
    left_sum = 0
    print(f"arr = {arr}, total_sum = {total_sum}")

    for i in range(len(arr)):
        right_sum = total_sum - left_sum - arr[i]
        picture = " ".join(f"[{n}]" if j == i else str(n)
                           for j, n in enumerate(arr))
        print(f"{picture}  i={i}  left_sum={left_sum}  right_sum={right_sum}")

        if left_sum == right_sum:
            print(f"Balanced -> {i}")
            return i
        left_sum += arr[i]

    print("No pivot -> -1")
    return -1


# Quick revision
# 1. right_sum = total_sum - left_sum - arr[i]
# 2. Order: find right_sum, compare, then add arr[i] to left_sum.
# 3. The pivot can be at either end, where the empty side has sum 0:
#    [2, 1, -1] -> 0, as the right side is 1 + (-1) = 0

print(getPivot(arr))  # 3

# Uncomment to see every step:
# debugGetPivot(arr)
# debugGetPivot([2, 1, -1])  # 0: the pivot is at the start
# debugGetPivot([1, 2, 3])   # -1: no pivot

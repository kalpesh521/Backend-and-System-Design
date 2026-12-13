# Subarray Product Less Than K
# Problem: array of positive integers nums. Count the contiguous subarrays
#          whose product is strictly less than k.
#
# Easy way to think:
#   Keep a window [left..right] whose product is < k.
#   For every right, count how many valid subarrays END at right.
#
# Key trick:
#   If window [left..right] is valid, then every subarray ending at right and
#   starting anywhere from left to right is also valid (shorter = smaller product).
#   Number of such subarrays = right - left + 1
#
# Idea (sliding window with two pointers):
#   right -> expands the window, multiplies the new element into prod
#   left  -> shrinks the window (divides prod) while product >= k
#   prod  -> product of elements currently inside the window
#
# Works only because all numbers are positive (product never decreases when
# the window grows, so shrinking always helps).

nums = [10,5,2,6]
k = 100


# -----------------------
# Brute force: check every subarray (i = start, j = end)
# Time: O(n^2) | Space: O(1)
def getSubarrayBruteForce(nums , k):
    n = len(nums)
    count = 0                           # total valid subarrays found

    for i in range(n):                  # i = start of subarray
        prod = 1                        # fresh product for each new start

        for j in range(i, n):           # j = end of subarray, extend one by one
            prod *= nums[j]             # multiply the new element into the product

            if prod < k:
                count += 1              # subarray nums[i..j] is valid
            else:
                break                   # product only grows (all positive), so every
                                        # longer subarray from i is invalid too -> stop early

    return count

# ------------------------------
# Optimized: sliding window, O(n)
def getSubarray(nums , k):

    left = 0            # start of window
    prod = 1            # product of window (1 = empty window)
    count = 0           # total valid subarrays found

    # Edge case: all numbers >= 1, so product is always >= 1.
    # If k <= 1, no product can be < k. Also avoids an endless shrink below.
    if (k<=1):
        return 0

    for right in range(len(nums)):      # right = end of window
        prod *=nums[right]              # add new element to the product

        while (prod >=k):               # product too big -> window invalid
            prod//=nums[left]           # remove the leftmost element from product
            left+=1                     # shrink window from the left

        # Window is valid now. All subarrays ending at 'right' and starting
        # at left, left+1, ..., right are valid -> that is (right-left+1) of them.
        count+=(right-left+1)

    return count

# Dry run: nums = [10,5,2,6], k = 100
#   right=0: prod=10            window [10]          -> +1  (total 1)
#   right=1: prod=50            window [10,5]        -> +2  (total 3)  [5],[10,5]
#   right=2: prod=100 >= k      shrink: prod=10, left=1
#                               window [5,2]         -> +2  (total 5)  [2],[5,2]
#   right=3: prod=60            window [5,2,6]       -> +3  (total 8)  [6],[2,6],[5,2,6]
#   answer = 8
#
# Complexity: O(n) time (left and right each move at most n times), O(1) space

print(getSubarrayBruteForce(nums,k))   # 8
print(getSubarray(nums,k))             # 8

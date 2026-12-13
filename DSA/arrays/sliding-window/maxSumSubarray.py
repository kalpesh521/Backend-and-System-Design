"""
Maximum Sum Subarray of size K  (Sliding Window)

Problem:
    Given an array and an integer k, find the maximum sum of any
    contiguous subarray of exactly k elements.

Brute force approach (getMaxCountBruteForce):
    - Outer loop i: start index of each window (0 .. n-k)
    - Inner loop j: add the k elements arr[i..i+k-1]
    - Track the max of all window sums
    - O(n * k), i.e. O(n^2) when k ~ n. Re-adds the same elements again
      and again -> that wasted work is what sliding window removes.

Algorithm (quick revision) - Sliding Window:
    1. Compute the sum of the first k elements -> first window.
    2. Slide the window one step right at a time:
         new_sum = old_sum + (element entering) - (element leaving)
    3. After every slide, update the max seen so far.
    4. Return the max.

Complexity:
    Brute force : O(n * k)  (re-sum every window)
    Sliding win : O(n) time, O(1) space

Dry run: arr = [1,4,5,2,6,12,33,9,3,2], k = 4
    window [1,4,5,2]    = 12   (initial)
    window [4,5,2,6]    = 12 + 6  - 1  = 17
    window [5,2,6,12]   = 17 + 12 - 4  = 25
    window [2,6,12,33]  = 25 + 33 - 5  = 53
    window [6,12,33,9]  = 53 + 9  - 2  = 60  <- max
    window [12,33,9,3]  = 60 + 3  - 6  = 57
    window [33,9,3,2]   = 57 + 2  - 12 = 47
    answer = 60
"""

arr = [1, 4, 5, 2, 6, 12, 33, 9, 3, 2]
k = 4


def getMaxCountBruteForce(arr, k):
    # Brute force: for every starting index i, add up k elements using j
    # Time: O(n * k) -> O(n^2) when k is close to n | Space: O(1)
    n = len(arr)
    max_sum = float("-inf")  # works even if all numbers are negative

    # i = start of window; last valid start is n-k
    for i in range(n - k + 1):
        current_sum = 0

        # j walks through the k elements of the window starting at i
        for j in range(i, i + k):
            current_sum += arr[j]

        # Keep the largest window sum seen so far
        max_sum = max(max_sum, current_sum)

    return max_sum


def getMaxCount(arr, k):
    # Optimized: Sliding Window, O(n)
    # Total number of elements in the array
    n = len(arr)

    # Step 1: sum of the first window (indices 0..k-1)
    window_sum = sum(arr[:k])

    # Best sum so far starts as the first window's sum
    max_sum = window_sum

    # Step 2: slide the window; i is the index of the element ENTERING
    for i in range(k, n):
        # Add the new element arr[i] (enters on the right)
        # Remove arr[i-k]         (leaves on the left)
        # -> O(1) update instead of re-summing k elements
        window_sum += arr[i] - arr[i - k]

        # Step 3: keep the larger of the best so far and current window
        max_sum = max(max_sum, window_sum)

    # Step 4: largest window sum found
    return max_sum


print(getMaxCountBruteForce(arr, k))  # 60
print(getMaxCount(arr, k))  # 60

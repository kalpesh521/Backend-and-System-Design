"""
Fruit Into Baskets (LeetCode 904)

You have 2 baskets. Each basket can hold only ONE type of fruit.
Walk along the trees (left to right, no skipping) and pick one fruit from each tree.
Find the MAXIMUM number of fruits you can collect.

In simple words:
    Find the longest continuous subarray that has AT MOST 2 different numbers.

Example:
    fruits = [1,2,3,2,2]
    Best = [2,3,2,2] -> length 4
"""

from collections import defaultdict

fruits = [1, 2, 3, 2, 2]


# ---------------------------------------------------------------
# Approach 1: Brute Force
# ---------------------------------------------------------------
# Idea:
#   Try every starting tree (i).
#   From there, keep picking fruits to the right (j) and remember
#   the fruit types we have seen in a set.
#   As soon as we see a 3rd type, stop, because we only have 2 baskets.
#   Keep track of the longest run we found.
#
# Time  : O(n^2)  -> two nested loops
# Space : O(1)    -> the set never holds more than 3 items
def getFruitsBruteForce(fruits):
    max_len = 0

    for i in range(len(fruits)):          # start picking from tree i
        types = set()                     # fruit types in our baskets

        for j in range(i, len(fruits)):   # keep walking to the right
            types.add(fruits[j])

            if len(types) > 2:            # a 3rd type means no basket is free
                break

            max_len = max(max_len, j - i + 1)   # fruits picked from i to j

    return max_len


# ---------------------------------------------------------------
# Approach 2: Optimized (Sliding Window + HashMap)
# ---------------------------------------------------------------
# Idea:
#   Keep a "window" [left ... right] that always holds AT MOST 2 fruit types.
#   - Move `right` forward and add that fruit to the window.
#   - If the window now has more than 2 types, shrink it from the
#     left until only 2 types remain.
#   - After each step the window is valid, so check whether it is the longest.
#
#   `count` stores: fruit type -> how many of that fruit are in the window.
#   len(count) = number of different fruit types in the window.
#
# Time  : O(n)  -> each element is added once and removed once
# Space : O(1)  -> the map holds at most 3 keys
def getFruits(fruits):
    left = 0                      # start of the window
    max_len = 0                   # best answer so far
    count = defaultdict(int)      # fruit type -> how often it appears in the window

    for right in range(len(fruits)):
        # Step 1: add the current fruit to the window
        count[fruits[right]] += 1

        # Step 2: more than 2 types? Shrink the window from the left
        while len(count) > 2:
            count[fruits[left]] -= 1          # remove one fruit from the left

            if count[fruits[left]] == 0:      # none of that type left in the window
                del count[fruits[left]]       # so remove the type completely

            left += 1                         # move the window start forward

        print(count)

        # Step 3: the window is valid now (at most 2 types), update the answer
        max_len = max(max_len, right - left + 1)

    return max_len


print("Brute Force :", getFruitsBruteForce(fruits))   # 4
print("Optimized   :", getFruits(fruits))             # 4

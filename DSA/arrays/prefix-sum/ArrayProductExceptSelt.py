# Product of Array Except Self (LeetCode 238)
# For each number, find the product of all the other numbers.
# Division is not allowed.
# [1, 2, 3, 4] -> [24, 12, 8, 6]

nums = [1, 2, 3, 4]

# Approach 1: Brute force
# For each index, multiply every number except the one at that index.
#
# Visual: _ is the number we skip
#   i=0    _  2  3  4     24
#   i=1    1  _  3  4     12
#   i=2    1  2  _  4      8
#   i=3    1  2  3  _      6
# Time: O(n^2), Space: O(1) without the answer
def getProductBrute(nums):
    answer = []
    for i in range(len(nums)):
        product = 1
        for j in range(len(nums)):
            if j != i:
                product *= nums[j]
        answer.append(product)
    return answer


# From brute force to optimal: the same products are found again and again.
# "Everything except me" = everything on my left * everything on my right.

# Approach 2 (optimal): Prefix product + suffix product
#
# Visual: at i = 2
#   1   2  [3]  4
#   |---|      |--|
#   left 2     right 4      answer 2 * 4 = 8
#
# Loop 1 stores the left products. Loop 2 multiplies in the right products.
# Time: O(n), Space: O(1) without the answer
def getProduct(nums):
    n = len(nums)
    answer = [0] * n

    # Loop 1: my left = neighbour's left * neighbour's number
    answer[0] =1   # nothing on the left; 1 changes nothing
    for i in range(1,n):
        answer[i] = answer[i-1] * nums[i-1]

    # Loop 2: rightproduct is a bag we carry from right to left.
    rightproduct = 1

    for i in range(n-1 , -1 ,-1 ):
        answer[i] *= rightproduct   # use the bag first
        rightproduct *= nums[i]     # then put my number in it
    return answer


# Dry run for [1, 2, 3, 4]
# After loop 1: answer = [1, 1, 2, 6]
#  i  left  rightproduct  answer[i]  rightproduct after
#  3   6         1            6              4
#  2   2         4            8             12
#  1   1        12           12             24
#  0   1        24           24             24


# Quick revision
# 1. Answer = left product * right product.
# 2. Loop 2 order: use rightproduct, then multiply it by my number.
#    The other way round, my own number gets into my answer.
# 3. Zeros work too: [2, 0, 3] -> [0, 6, 0]
# 4. Clue: "everything except me" -> prefix and suffix.

print(getProductBrute(nums))  # [24, 12, 8, 6]
print(getProduct(nums))       # [24, 12, 8, 6]

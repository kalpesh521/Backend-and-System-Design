# Continuous Subarray Sum (LeetCode 523)
# Is there a subarray of at least 2 numbers whose sum is a multiple of k?
# nums = [24, 2, 4, 6, 7], k = 6 -> True ([24, 2, 4] = 30 = 6 * 5)
# 0 is also a multiple of k. The numbers are never negative, and k >= 1.

nums = [24, 2, 4, 6, 7]
k = 6

# Approach 1: Brute force
# Try every start, and grow the subarray to the right one number at a time.
#
# Visual: nums = [1, 2, 4], k = 6
#   start=0   [1  2] 4     sum 3   no
#             [1  2  4]    sum 7   no
#   start=1    1 [2  4]    sum 6   yes, return True
#
# Keep a running total, so we never add up the same numbers again.
# (Calling sum() for every subarray would make it O(n^3).)
# Time: O(n^2), Space: O(1)
def subarraySumBrute(nums, k):
    for start in range(len(nums)):
        total = nums[start]

        # end begins at start + 1, so the length is always at least 2.
        for end in range(start + 1, len(nums)):
            total += nums[end]
            if total % k == 0:
                return True
    return False


# From brute force to optimal: the inner loop looks for an end that makes a
# multiple of k. The map answers that in one lookup: "have I seen this
# remainder before?"

# Approach 2 (optimal): Prefix sum remainder + hash map
# remainder = prefix_sum % k
#
# Visual: same remainder twice -> the part in between is a multiple of k
#   nums = [1, 2, 4], k = 6
#
#   index       -1    0    1    2
#   nums              1    2    4
#   prefix       0    1    3    7
#   remainder    0    1    3    1
#                     |         |
#                     |---------|  7 - 1 = 6, so [2, 4] is a multiple of 6
#
#   |--- older prefix ---|--- multiple of k ---|
#   |--------------- prefix_sum ---------------|
#      remainder r                        remainder r again
#
# Both prefixes have the same extra r, so subtracting them removes it.
#
# Length: the subarray starts just after the older index, so
#   length = i - older index   (above: 2 - 0 = 2, which is enough)
# Time: O(n), Space: O(min(n, k)), as there are only k possible remainders
def subarraySum(nums , k):
    # remainder -> first index where it was seen.
    # The empty prefix has remainder 0 and sits before index 0, so at -1.
    # Without it we miss subarrays that start at index 0, such as [24, 2, 4].
    remainder_map = {0:-1}
    prefix_sum = 0

    for i in range(len(nums)):
        prefix_sum += nums[i]
        remainder = prefix_sum % k

        if remainder in remainder_map:
            # Too short? Keep the old index: the earliest one gives the
            # longest subarray, so it can still work later.
            if i - remainder_map[remainder] >=2 :
                return True
        else:
            # New remainder: save it. This else belongs to the outer if.
            remainder_map[remainder] = i
    return False


# Dry run for [24, 2, 4, 6, 7], k = 6
# Start: remainder_map = {0:-1}
#  i  num  prefix_sum  remainder  seen at  length       map after
#  0   24      24          0        -1     1 (short)    {0:-1}
#  1    2      26          2        no     -            {0:-1, 2:1}
#  2    4      30          0        -1     3, True


# Common mistake: putting the else under the inner if
#   if remainder in remainder_map:
#       if i - remainder_map[remainder] >= 2: return True
#       else: remainder_map[remainder] = i     <- wrong place
# 1. New remainders are never saved: [1, 2, 4], k = 6 gives False.
# 2. The first index gets overwritten:  [6, 6], k = 6 gives False.
#
#   [6, 6]      index  -1    0    1
#               rem     0    0    0
#   keep -1:            |---------|   length 2, True
#   overwrite with 0:        |----|   length 1, False (wrong)


# Debug helper for brute force: prints every subarray it tries.
# [ ] marks the current subarray.
def debugSubarraySumBrute(nums, k):
    print(f"nums = {nums}, k = {k}")

    for start in range(len(nums)):
        total = nums[start]
        for end in range(start + 1, len(nums)):
            total += nums[end]
            picture = " ".join(("[" if j == start else "") + str(n)
                               + ("]" if j == end else "")
                               for j, n in enumerate(nums))
            print(f"{picture}  start={start}  end={end}  total={total}"
                  f"  remainder={total % k}")
            if total % k == 0:
                print("Answer: True")
                return True

    print("Answer: False")
    return False


# Debug helper: same logic as subarraySum, but prints every step.
# [ ] marks the current number.
def debugSubarraySum(nums, k):
    remainder_map = {0: -1}
    prefix_sum = 0
    print(f"nums = {nums}, k = {k}, map = {remainder_map}")

    for i in range(len(nums)):
        prefix_sum += nums[i]
        remainder = prefix_sum % k
        picture = " ".join(f"[{n}]" if j == i else str(n)
                           for j, n in enumerate(nums))
        print(f"{picture}  i={i}  prefix_sum={prefix_sum}"
              f"  remainder={remainder}")

        if remainder in remainder_map:
            first = remainder_map[remainder]
            length = i - first
            print(f"    seen at index {first}, length = {i} - ({first})"
                  f" = {length}")
            if length >= 2:
                part = nums[first + 1:i + 1]
                print(f"    match: nums[{first + 1}..{i}] = {part},"
                      f" sum = {sum(part)}")
                print("Answer: True")
                return True
            print("    too short, keep the old index")
        else:
            remainder_map[remainder] = i
            print(f"    new remainder, map={remainder_map}")

    print("Answer: False")
    return False


# Quick revision
# 1. Same remainder twice = the part in between is a multiple of k.
# 2. Start with {0: -1}.
# 3. length = i - first index, and it must be at least 2.
# 4. Save only new remainders. Never overwrite the first index.
# 5. SubarraySumK stores counts, because it counts subarrays. Here we need
#    a length, so we store the first index.

print(subarraySumBrute(nums, k))  # True
print(subarraySum(nums , k ))  # True

# Uncomment to see every step:
# debugSubarraySumBrute([1, 2, 4], 6)
# debugSubarraySum(nums, k)
# debugSubarraySum([1, 2, 4], 6)  # True: [2, 4], needs new remainders saved
# debugSubarraySum([6, 6], 6)     # True: needs the first index kept
# debugSubarraySum([1, 6], 6)     # False: [6] alone is too short

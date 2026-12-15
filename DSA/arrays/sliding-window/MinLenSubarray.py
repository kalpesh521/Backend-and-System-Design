# Problem: find the length of the smallest contiguous subarray whose sum >= target.
# Return 0 if no such subarray exists. (All numbers are positive.)

nums = [ 1,4,4]
# nums = [ 2,3,1,2,4,3]
target = 4
# target = 7


# ---------- Approach 1: Brute force ----------
# Try every start index, and extend the end until the sum reaches target.
# Time: O(n^2), Space: O(1)
def getMinLenBrute(nums , target):
    min_length = float('inf')

    # Step 1: pick each index as the start of the subarray
    for start in range(len(nums)):
        total = 0  # new start, so the sum begins again from 0

        # Step 2: extend the subarray one element at a time
        for end in range(start , len(nums)):
            total+=nums[end]

            # Step 3: target reached, so record the length
            if total >= target:
                min_length = min(min_length , end - start + 1)
                break  # going further only makes it longer

    # Step 4: still infinity means no subarray was found
    return 0 if min_length == float('inf') else min_length


# ---------- Approach 2: Sliding window ----------
# Keep one running sum: grow the window from the right, shrink it from the left.
# Time: O(n) (each element is added once and removed at most once), Space: O(1)
def getMinLen(nums , target):
    # Step 1: window is nums[left..right], starting at index 0
    left = 0 

    # float('inf') is larger than any number, so the first valid length
    # always replaces it: min(inf, 2) -> 2
    # Starting with 0 would be wrong: min(0, 2) -> 0 forever
    min_length = float('inf')
    sum = 0 

    # Step 2: expand the window by moving right
    for right in range(len(nums)):
        sum+=nums[right]

        # Step 3: while the window is valid, record its length and shrink it.
        # 'while' and not 'if', because it may stay valid after one removal
        while (sum >= target):
            min_length = min(min_length , right - left + 1)  # +1: both ends count
            sum-=nums[left]  # remove the leftmost element
            left+=1

    # Step 4: still infinity means no window ever reached target
    return 0 if min_length == float('inf') else min_length

# Dry run: nums = [1,4,4], target = 4
# right=0: sum=1           -> less than 4, expand
# right=1: sum=5, left=0   -> length 2, min=2, remove 1 -> sum=4
#          sum=4, left=1   -> length 1, min=1, remove 4 -> sum=0
# right=2: sum=4, left=2   -> length 1, min=1, remove 4 -> sum=0
# Answer: 1

print("Brute force:", getMinLenBrute(nums , target))
print("Sliding window:", getMinLen(nums , target))

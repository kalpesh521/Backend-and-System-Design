# Max Consecutive Ones III
# Problem: binary array nums, you may flip at most k zeros to 1.
#          Find the longest run of consecutive 1s possible.
#
# Easy way to think:
#   "Find the longest window that contains AT MOST k zeros."
#   (zeros inside the window are the ones we flip, so the whole window becomes 1s)
#
# Idea (sliding window with two pointers):
#   right -> keeps moving forward, adds a new element to the window
#   left  -> moves forward only when the window has too many zeros (> k)
#   zeroCount -> how many zeros are currently inside the window

nums= [ 1,1,0,0,0,1,1,1,0,0,1,0]
k = 2

# -----------------------
# Approach 1: Standard sliding window (shrink with while loop)
# Looks nested, but it is still O(n): left and right each move at most n times.
def countWindowOne(nums , k ):
    zeroCount = 0          # zeros currently inside the window
    maxCount = 0           # best (longest) window seen so far
    left = 0               # start of window
    n = len(nums)

    for right in range(n):             # right = end of window, expand one by one
        if (nums[right]==0):
            zeroCount+=1               # new element is 0 -> one more zero in window

        while(zeroCount > k):          # too many zeros -> window is invalid
            if nums[left] == 0:
                zeroCount-=1           # the zero leaving the window, so count drops
            left+=1                    # shrink window from the left until valid again

        maxCount = max(maxCount ,right-left+1)   # window is valid now, record its length
    return maxCount

# ------------------------------
# Approach 2: Optimized, no while loop (window never shrinks)
#
# Trick: we only care about the MAX length, so the window size can never decrease.
#   - If window is valid   -> it grows by 1 (right moves, left stays)
#   - If window is invalid -> left moves by 1 too, so size stays the same (slides)
# The window may hold > k zeros at some moments, but it never gets bigger
# than the best valid size found, so the final size = the answer.

def countWindowOneOptimized(nums , k ):
    zeroCount = 0
    maxCount = 0           # not needed here, final window size is the answer
    left = 0
    n = len(nums)

    for right in range(n):
        if (nums[right]==0):
            zeroCount+=1               # count zero entering the window

        if (zeroCount > k):            # 'if' instead of 'while': move left only ONCE
            if nums[left] == 0:
                zeroCount-=1           # zero leaving the window
            left+=1                    # slide window right, size stays same

    return n-left                      # window ends at n-1, so its size = n - left


print(countWindowOne(nums , k))             # 6
print(countWindowOneOptimized(nums , k))    # 6

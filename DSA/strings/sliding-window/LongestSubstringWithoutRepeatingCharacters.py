# Longest Substring Without Repeating Characters (LeetCode 3)
# Find the length of the longest substring with no repeated character.
# "abcabcbb" -> 3 ("abc")
# A substring is continuous: in "pwwkew", "wke" counts but "pwke" does not.

s = "abcabcbb"


# Visual: brute force restarts from every letter ("abcabcbb")
#  [a b c]a b c b b      start 0: stops at the second a, length 3
#   a[b c a]b c b b      start 1: stops at the second b, length 3
#   a b[c a b]c b b      start 2: stops at the second c, length 3
#   ... the later starts are never longer than 3

# Approach 1: Brute force
# From every start, extend right until a character repeats.
# Time: O(n^2), Space: O(k), where k = number of different characters
def lengthSubstringBruteForce(s):
    max_len = 0

    for start in range(len(s)):
        seen = set()  # characters in the current substring

        for end in range(start, len(s)):
            if s[end] in seen:
                break  # going further keeps the repeat, so try the next start
            seen.add(s[end])
            max_len = max(max_len, end - start + 1)

    return max_len


# Visual: left jumps past the repeat
#  [a b c]a b c b b      no repeat, length 3
#   ^     ^
#   |     a enters, but a is already in the window at index 0
#   left jumps to 0 + 1 = 1
#   a[b c a]b c b b      no repeat again, length 3
#
# Visual: why max() is needed ("abba", last step)
#   a b[b]a              left = 2, and mp['a'] = 0 is outside the window
#   a b[b a]             with max(): left stays 2, length 2 (correct)
#   a[b b a]             without max(): left goes back to 1, b repeats (wrong)

# Approach 2: Sliding window + hash map
# Brute force re-checks the same characters for every start.
# Here, left jumps straight past the repeat, so right scans the string only once.
# Time: O(n), Space: O(k)
def lengthSubstring(s):
    mp = {}      # character -> last index where it was seen
    left = 0     # start of the window; s[left..right] never has a repeat
    max_len = 0

    for right in range(len(s)):
        if s[right] in mp:
            # Move left to just after the previous copy of this character.
            # max() stops left from moving back when that copy is already
            # outside the window. Example "abba": at the last 'a', left is 2
            # but mp['a'] + 1 is 1. Without max() the answer would be 3, not 2.
            left = max(left , mp[s[right]] + 1)
        mp[s[right]] = right  # save the latest index
        max_len = max(max_len , right - left + 1 )  # +1 as both ends count

    return max_len


# Dry run for "abcabcbb"
# right  char  left  window  max_len
#   0     a     0     a        1
#   1     b     0     ab       2
#   2     c     0     abc      3
#   3     a     1     bca      3
#   4     b     2     cab      3
#   5     c     3     abc      3
#   6     b     5     cb       3
#   7     b     7     b        3

print(lengthSubstringBruteForce(s))  # 3
print(lengthSubstring(s))            # 3

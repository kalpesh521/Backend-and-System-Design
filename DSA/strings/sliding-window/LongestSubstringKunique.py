# Longest Substring With Exactly K Unique Characters
# Find the length of the longest substring with exactly k different characters.
# Return -1 if there is none.
# "aabac", k = 2 -> 4 ("aaba")

s = "aabac"
k = 2


# Visual: brute force restarts from every letter ("aabac", k = 2)
#  [a a b a]c      start 0: c would be the 3rd unique, length 4
#   a[a b a]c      start 1: c would be the 3rd unique, length 3
#   a a[b a]c      start 2: c would be the 3rd unique, length 2
#   a a b[a c]     start 3: end of string, length 2
#   a a b a[c]     start 4: only 1 unique, does not count

# Approach 1: Brute force
# From every start, extend right until there are more than k unique characters.
# Time: O(n^2), Space: O(k)
def LongestStingKBruteForce(s):
    max_len = -1

    for start in range(len(s)):
        seen = set()  # unique characters in the current substring

        for end in range(start, len(s)):
            seen.add(s[end])
            if len(seen) > k:
                break  # going further never reduces the unique count
            if len(seen) == k:
                max_len = max(max_len, end - start + 1)

    return max_len


# Visual: grow on the right, shrink from the left ("aabac", k = 2)
#  [a a b a]c      2 unique, length 4 (best)
#  [a a b a c]     c enters: 3 unique, too many, so shrink
#   a[a b a c]     remove a: still 3 unique (a, b, c)
#   a a[b a c]     remove a: still 3 unique (one a is left)
#   a a b[a c]     remove b: 2 unique, valid again, length 2

# Approach 2: Sliding window + frequency map
# Grow the window with right. When it has too many unique characters,
# shrink it from the left until it is valid again.
# Time: O(n), as left and right each move forward at most n times.
#       The while loop inside the for loop does not make it O(n^2).
# Space: O(k), as the map never holds more than k + 1 characters
def LongestStingK(s):
    left = 0
    max_len = -1  # stays -1 if no window has exactly k unique characters
    mp = {}       # character -> its count in the window; len(mp) = unique count

    for right in range(len(s)):
        # Add the new character to the window.
        mp[s[right]] = mp.get(s[right], 0) + 1

        # Too many unique characters: remove from the left.
        # This is while, not if, because one removal may not be enough:
        # in "aabac", adding 'c' needs three removals (a, a, b).
        while len(mp) > k:
            mp[s[left]] -= 1

            # Delete at 0, otherwise len(mp) still counts a character
            # that is no longer in the window.
            if mp[s[left]] == 0:
                del mp[s[left]]
            left += 1

        # The window can still have fewer than k, so check for exactly k.
        # For the "at most k" version of this question, remove this check
        # and start max_len at 0.
        if len(mp) == k:
            max_len = max(max_len, right - left + 1)
    return max_len


# Approach 3: Sliding window + frequency array
# Same window, but the counts are in a list of 26 numbers, one per letter.
# ord(ch) - ord('a') gives the index: 'a' -> 0, 'b' -> 1, ... 'z' -> 25
# Works only for lowercase a-z. Use the map for any other characters.
# Time: O(n), Space: O(1), as the list is always 26 long
def LongestStingKArray(s):
    left = 0
    max_len = -1
    freq = [0] * 26
    unique = 0  # len(freq) is always 26, so count unique characters ourselves

    for right in range(len(s)):
        i = ord(s[right]) - ord('a')
        if freq[i] == 0:
            unique += 1  # 0 -> 1: a new character enters the window
        freq[i] += 1

        while unique > k:
            j = ord(s[left]) - ord('a')
            freq[j] -= 1
            if freq[j] == 0:
                unique -= 1  # 1 -> 0: this character has left the window
            left += 1

        if unique == k:
            max_len = max(max_len, right - left + 1)
    return max_len


# Map or array for counting?
#                 Map (dict)              Array (list of 26)
# Characters      any                     a fixed set, such as a-z
# Unique count    len(mp)                 separate variable
# At count 0      delete the key          unique -= 1
# Space           O(k)                    O(1)
# Use the array when the question says "lowercase English letters only".
# For all ASCII characters, use [0] * 128 with ord(ch) as the index.


# Dry run for "aabac", k = 2
# right  char  left  window  mp            max_len
#   0     a     0     a      {a:1}           -1
#   1     a     0     aa     {a:2}           -1
#   2     b     0     aab    {a:2, b:1}       3
#   3     a     0     aaba   {a:3, b:1}       4
#   4     c     3     ac     {a:1, c:1}       4

print(LongestStingKBruteForce(s))  # 4
print(LongestStingK(s))            # 4
print(LongestStingKArray(s))       # 4

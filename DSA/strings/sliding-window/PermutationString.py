# Permutation in String (LeetCode 567)
# Return True if s2 contains any permutation of s1 as a substring.
# s1 = "ab", s2 = "eidbaooo" -> True ("ba" is inside s2)
# s1 = "ab", s2 = "eidboaoo" -> False (b and a are not next to each other)
#
# Permutation = same letters, same counts, any order.
# So the question really asks: does s2 have a window of length len(s1)
# with the same letter counts as s1?

from collections import defaultdict

s1 = "ab"
s2 = "eidbaooo"


# Visual: brute force checks every window of length 2
#   e i d b a o o o
#  [e i]                sorted "ei" != "ab"
#    [i d]              sorted "di" != "ab"
#      [d b]            sorted "bd" != "ab"
#        [b a]          sorted "ab" == "ab" -> True

# Approach 1: Brute force
# Take every substring of s2 that is as long as s1 and compare the letters.
# Two strings are permutations of each other if they are equal after sorting:
# sorted("ba") == sorted("ab") -> ['a', 'b'] == ['a', 'b']
# With m = len(s1) and n = len(s2):
# Time: O(n * m log m), as up to n windows are sorted, each of length m
# Space: O(m)
def permutationStringBruteForce(s1, s2):
    m = len(s1)
    target = sorted(s1)  # sort s1 only once

    # The last window starts at len(s2) - m, and + 1 includes it in range().
    # If s1 is longer than s2, the range is empty and we return False.
    for start in range(len(s2) - m + 1):
        window = s2[start:start + m]
        if sorted(window) == target:
            return True

    return False


# Approach 2: Sliding window + frequency map
# Brute force sorts every window again, but the next window differs by only
# two letters: one enters on the right and one leaves on the left.
# So keep the counts and update just those two letters.
#
# Visual: the window slides one step
#   e i [d b] a o o o
#        |    |
#        |    a enters (still needed, so count -= 1)
#        d leaves (it was an extra, so count does not change)
#   e i d [b a] o o o     count = 0 -> True
#
# Think of s1 as a shopping list:
# mp[ch] = how many of ch we still need
#          > 0: still needed, 0: have enough, < 0: have extra
# count  = how many letters are still missing in total; 0 means found
# Time: O(n + m), Space: O(k), where k = number of different characters
def premutationString(s1, s2):
    if len(s1) > len(s2):
        return False  # a longer string can never fit inside s2

    mp = defaultdict(int)  # a letter that is not in s1 starts at 0
    count = len(s1)
    left = 0

    # Write the shopping list: "ab" -> {a:1, b:1}
    for c in s1:
        mp[c] += 1


    for right in range(len(s2)):
        ch = s2[right]

        val = mp[ch]

        # Letter enters. It helps only if we still needed it (val > 0).
        # Its count goes down either way, so extra letters become negative.
        if val > 0 :
            count -= 1
        mp[ch] = val -1

        if count == 0 :
            return True

        # The window is full but did not match: remove the left letter,
        # so there is room for the next one.
        if right -left + 1 ==  len(s1):
            leftChar = s2[left]
            leftVal = mp[leftChar]

            # Letter leaves. If leftVal >= 0 it was a useful one, so it is
            # missing again. If negative, it was only an extra: no change.
            if leftVal >=0:
                count+=1
            mp[leftChar] = leftVal + 1
            left+=1
    return False


# Output for s1 = "ab", s2 = "eidbaooo" (mp left out to keep it short)
# [e]idbaooo   +e (extra)   count=2
# [ei]dbaooo   +i (extra)   count=2   then -e (was extra)  count=2
# e[id]baooo   +d (extra)   count=2   then -i (was extra)  count=2
# ei[db]aooo   +b (needed)  count=1   then -d (was extra)  count=1
# eid[ba]ooo   +a (needed)  count=0   Found "ba" -> True


# Quick revision
# 1. Permutation -> order does not matter, compare counts.
# 2. Window size is fixed at len(s1), so use if (not while) to shrink:
#    one letter in, one letter out.
# 3. Entering: val > 0 -> count -= 1, then mp[ch] -= 1
# 4. Leaving:  val >= 0 -> count += 1, then mp[ch] += 1
#    Easy to mix up: > 0 when entering, >= 0 when leaving.
#    0 on leaving means we had exactly enough, so losing one hurts.
# 5. Same idea: Find All Anagrams in a String (LeetCode 438).
#    There, save left instead of returning True.

print(permutationStringBruteForce(s1, s2))  # True
print(premutationString(s1, s2))            # True

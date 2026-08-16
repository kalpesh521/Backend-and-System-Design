"""
Valid Palindrome II — brute force + optimized (two pointers)

Problem: Return True if the string can become a palindrome by deleting
  AT MOST ONE character. Otherwise False.

Examples:
  "aba"  → True  (already palindrome, delete 0)
  "abca" → True  (delete 'b' → "aca", or delete 'c' → "aba")
  "abc"  → False (need to delete more than one)


────────────────────────────────────────────────────────────────────────────
1) BRUTE FORCE
────────────────────────────────────────────────────────────────────────────
  For each index i, build string without s[i] and check if it is a palindrome.
  Also check the original string (delete 0 chars).

  Time  : O(n²) — n candidates × O(n) palindrome check
  Space : O(n)  — temporary string (or O(1) if check by indices)


────────────────────────────────────────────────────────────────────────────
2) OPTIMIZED — Two Pointers + one skip
────────────────────────────────────────────────────────────────────────────
  Compare from both ends. On first mismatch, try TWO options:
    - skip left  char  → check remaining [left+1 ... right]
    - skip right char  → check remaining [left ... right-1]
  If either sub-range is a palindrome → True. Else False.
  If no mismatch until pointers meet → True (already palindrome).

  Why only one mismatch attempt?
    We are allowed at most one deletion. After skipping once, the helper
    must match perfectly with no further skips.

  Time  : O(n)
  Space : O(1)
"""


# ─── 1) Brute Force ───────────────────────────────────────────────────────

def valid_palindrome_ii_brute(s: str) -> bool:
    def is_palindrome(t: str) -> bool:
        return t == t[::-1]

    if is_palindrome(s):
        return True

    for i in range(len(s)):
        # delete character at index i
        if is_palindrome(s[:i] + s[i + 1 :]):
            return True

    return False


# ─── 2) Optimized — Two Pointers ──────────────────────────────────────────

def valid_palindrome_ii(s: str) -> bool:
    def is_valid(l: int, r: int) -> bool:
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    left, right = 0, len(s) - 1

    while left < right:
        if s[left] != s[right]:
            # try deleting left OR right character (at most one deletion)
            return is_valid(left + 1, right) or is_valid(left, right - 1)
        left += 1
        right -= 1

    return True


# ─── Tests ────────────────────────────────────────────────────────────────

tests = [
    "aba",    # True
    "abca",   # True
    "abc",    # False
    "a",      # True
    "deeee",  # True
    "cbbcc",  # True
]

for s in tests:
    print(f"{s!r}")
    print(f"  brute     → {valid_palindrome_ii_brute(s)}")
    print(f"  optimized → {valid_palindrome_ii(s)}")
    print()

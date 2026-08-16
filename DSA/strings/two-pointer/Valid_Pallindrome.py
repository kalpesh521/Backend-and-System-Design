"""
Valid Palindrome — brute force + optimized (two pointers)

Problem: A phrase is a palindrome if, after converting all uppercase letters
  into lowercase and removing all non-alphanumeric characters, it reads the
  same forward and backward.

Example:
  "A man, a plan, a canal: Panama" → True
  "race a car"                     → False
  " "                              → True


────────────────────────────────────────────────────────────────────────────
1) BRUTE FORCE
────────────────────────────────────────────────────────────────────────────
  1. Build a cleaned string: keep only alphanumeric chars, lowercased.
  2. Compare cleaned string with its reverse.
  3. Equal → True, else False.

  Time  : O(n) — one pass to clean + one reverse compare
  Space : O(n) — stores the cleaned string


────────────────────────────────────────────────────────────────────────────
2) OPTIMIZED — Two Pointers (Opposite Ends)
────────────────────────────────────────────────────────────────────────────
  Place l at start, r at end. Move inward while skipping non-alnum.
  Compare lowercase chars; if mismatch → False. If they meet → True.

  Why better?
    No extra cleaned string — compare in place.
    Still O(n) time, but O(1) extra space.

  Time  : O(n)
  Space : O(1)
"""


# ─── 1) Brute Force ───────────────────────────────────────────────────────

def valid_palindrome_brute(s: str) -> bool:
    cleaned = []
    for ch in s:
        if ch.isalnum():
            cleaned.append(ch.lower())

    cleaned = "".join(cleaned)
    return cleaned == cleaned[::-1]


# ─── 2) Optimized — Two Pointers ──────────────────────────────────────────

def valid_palindrome(s: str) -> bool:
    l = 0
    r = len(s) - 1

    while l < r:
        if not s[l].isalnum():
            l += 1
        elif not s[r].isalnum():
            r -= 1
        else:
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1

    return True


# ─── Tests ────────────────────────────────────────────────────────────────

tests = [
    "A man, a plan, a canal: Panama",  # True
    "race a car",                      # False
    " ",                               # True
    "Madawe",                          # False
    "Madam",                           # True
]

for s in tests:
    print(f"{s}")
    print(f"  brute     → {valid_palindrome_brute(s)}")
    print(f"  optimized → {valid_palindrome(s)}")
    print()

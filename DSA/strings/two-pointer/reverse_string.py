"""
Reverse String — brute force + optimized (two pointers)

Problem: Reverse a string (character array) in place.
  Input : ["h","e","l","l","o"]
  Output: ["o","l","l","e","h"]


────────────────────────────────────────────────────────────────────────────
1) BRUTE FORCE
────────────────────────────────────────────────────────────────────────────
  Create a new list, append characters from end → start, then copy back
  (or return the new list if not required in-place).

  Time  : O(n)
  Space : O(n) — extra array


────────────────────────────────────────────────────────────────────────────
2) OPTIMIZED — Two Pointers (Opposite Ends)
────────────────────────────────────────────────────────────────────────────
  Place l at start, r at end.
  While l < r: swap s[l] and s[r], then l++, r--.

  Why better?
    Swaps in place — no extra array needed.

  Time  : O(n)
  Space : O(1)
"""


# ─── 1) Brute Force ───────────────────────────────────────────────────────

def reverse_string_brute(s: list[str]) -> None:
    """Reverse using an extra array, then copy back in place."""
    reversed_chars = []
    for i in range(len(s) - 1, -1, -1):
        reversed_chars.append(s[i])

    for i in range(len(s)):
        s[i] = reversed_chars[i]


# ─── 2) Optimized — Two Pointers ──────────────────────────────────────────

def reverse_string(s: list[str]) -> None:
    """Reverse in place with two pointers."""
    l = 0
    r = len(s) - 1

    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1
        r -= 1
    return s


# ─── Tests ────────────────────────────────────────────────────────────────

tests = [
    ["h", "e", "l", "l", "o"],
    ["H", "a", "n", "n", "a", "h"],
    ["a"],
    [],
]

# for original in tests:
#     a = original.copy()
#     b = original.copy()
#     reverse_string_brute(a)
#     reverse_string(b)
#     print(f"input     : {original!r}")
#     print(f"  brute   → {a!r}")
#     print(f"  two-ptr → {b!r}")
#     print()

print(reverse_string(["h", "e", "l", "l", "o"]))